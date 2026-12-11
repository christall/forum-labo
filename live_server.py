#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
live_server.py — serveur web minimal pour le mode --live du forum.

Bibliothèque standard uniquement (http.server + un thread) : aucune
dépendance supplémentaire, quelques Mo de RAM — adapté à une VM de 2 Go.
Les événements du forum sont diffusés en SSE (Server-Sent Events) aux
navigateurs connectés.

Le forum (thread principal) appelle `bus.emettre(...)` ; le serveur web
(tourne dans un thread d'arrière-plan) lit la même file d'événements
protégée par un verrou — tout est thread-safe. Si le serveur plante ou si
le port est occupé, le forum continue normalement sans streaming.

Usage (depuis forum.py --live) :
    bus = demarrer_live()
    bus.emettre("agent_start", agent="Explorateur", modele="gpt-oss-120b", tour=1)
"""

import copy
import html
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import quote

# Écouté sur toutes les interfaces : l'accès se fait depuis le PC via un
# tunnel SSH (voir README). Pour n'exposer le flux qu'en local (recommandé,
# et suffisant avec `ssh -L`), passer HOTE à "127.0.0.1".
HOTE = "0.0.0.0"
PORT = 8000

# ---------------------------------------------------------------------------
# Page servie sur « / » : HTML + CSS + JS minimal, aucun build, aucun framework.
# Le JavaScript ouvre un flux EventSource sur /events et anime les bulles.
# ---------------------------------------------------------------------------

JS_MARKDOWN = r"""
function echapperHtml(s) {
  return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
          .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
}

function rendreInline(texte) {
  // code inline d'abord (les backticks ne sont pas affectés par l'échappement)
  texte = texte.replace(/`([^`]+)`/g, (m, code) => "<code>" + code + "</code>");
  // gras puis italique (l'italique exige un caractère non-espace aux bords
  // pour ne pas casser des écritures comme « 2 * n_layers * 4 »)
  texte = texte.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  texte = texte.replace(/\*([^\s*][^*]*?[^\s*])\*/g, "<em>$1</em>");
  texte = texte.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g,
    '<a href="$2" target="_blank" rel="noopener">$1</a>');
  // <br> littéral (souvent émis par les agents dans les cellules de tableau)
  texte = texte.replace(/&lt;br\s*\/?&gt;/gi, "<br>");
  return texte;
}

function estLigneTableau(l) { return l.indexOf("|") !== -1; }

function parseCellules(l) {
  let t = l.trim();
  if (t.startsWith("|")) t = t.slice(1);
  if (t.endsWith("|")) t = t.slice(0, -1);
  return t.split("|").map(c => c.trim());
}

function rendreTableau(lignes) {
  // une ligne de séparation valide : uniquement | - : et espaces, avec un |
  const sepIdx = lignes.findIndex(l =>
    /^[\s|:\-]+$/.test(l.trim()) && l.indexOf("-") !== -1 && l.indexOf("|") !== -1);
  if (sepIdx < 1) return null;
  const entete = parseCellules(lignes[sepIdx - 1]);
  if (!entete.length) return null;
  let html = "<table><thead><tr>";
  entete.forEach(c => { html += "<th>" + rendreInline(c) + "</th>"; });
  html += "</tr></thead><tbody>";
  for (let j = sepIdx + 1; j < lignes.length; j++) {
    if (!estLigneTableau(lignes[j])) continue;
    const cellules = parseCellules(lignes[j]);
    html += "<tr>";
    entete.forEach((_, k) => { html += "<td>" + rendreInline(cellules[k] || "") + "</td>"; });
    html += "</tr>";
  }
  html += "</tbody></table>";
  return html;
}

function rendreMarkdown(src) {
  if (!src) return "";
  const lignes = echapperHtml(String(src)).split("\n");
  const out = [];
  let i = 0;
  while (i < lignes.length) {
    const l = lignes[i];

    // bloc de code ``` (fermeture facultative en fin de texte)
    if (/^\s*```/.test(l)) {
      const buf = [];
      i++;
      while (i < lignes.length && !/^\s*```/.test(lignes[i])) { buf.push(lignes[i]); i++; }
      if (i < lignes.length) i++;
      out.push("<pre><code>" + buf.join("\n") + "</code></pre>");
      continue;
    }

    // tableau : groupe de lignes contenant | (avec sa ligne de séparation)
    if (estLigneTableau(l)) {
      const groupe = [];
      while (i < lignes.length &&
             (estLigneTableau(lignes[i]) || /^[\s|:\-]+$/.test(lignes[i].trim()))) {
        groupe.push(lignes[i]); i++;
      }
      out.push(rendreTableau(groupe) || groupe.map(rendreInline).join("<br>"));
      continue;
    }

    // titre
    const mTitre = l.match(/^(#{1,6})\s+(.*)$/);
    if (mTitre) {
      const n = mTitre[1].length;
      out.push("<h" + n + ">" + rendreInline(mTitre[2]) + "</h" + n + ">");
      i++;
      continue;
    }

    // liste (puce -, * ou • ; ou numérotée) — les lignes indentées qui suivent
    // sont rattachées à la puce précédente
    if (/^\s*(?:[-*•·]|\d+\.)\s+/.test(l)) {
      const ordonnee = /^\s*\d+\.\s+/.test(l);
      const items = [];
      while (i < lignes.length) {
        const m = lignes[i].match(/^\s*(?:[-*•·]|\d+\.)\s+(.*)$/);
        if (!m) break;
        let contenu = m[1];
        i++;
        while (i < lignes.length && /^\s{2,}\S/.test(lignes[i]) &&
               !/^\s*```/.test(lignes[i]) && !estLigneTableau(lignes[i]) &&
               !/^\s*#{1,6}\s/.test(lignes[i])) {
          contenu += "<br>" + lignes[i].trim();
          i++;
        }
        items.push(rendreInline(contenu));
      }
      const balise = ordonnee ? "ol" : "ul";
      out.push("<" + balise + ">" + items.map(x => "<li>" + x + "</li>").join("") +
               "</" + balise + ">");
      continue;
    }

    // citation (le « > » est déjà échappé en &gt; à ce stade)
    if (/^\s*&gt;\s?/.test(l)) {
      const buf = [];
      while (i < lignes.length && /^\s*&gt;\s?/.test(lignes[i])) {
        buf.push(lignes[i].replace(/^\s*&gt;\s?/, ""));
        i++;
      }
      out.push("<blockquote>" + buf.map(rendreInline).join("<br>") + "</blockquote>");
      continue;
    }

    // ligne horizontale
    if (/^\s*(?:---+|\*\*\*+)\s*$/.test(l)) { out.push("<hr>"); i++; continue; }

    // ligne vide : fin de paragraphe courant
    if (/^\s*$/.test(l)) { i++; continue; }

    // paragraphe (accumulé jusqu'à un marqueur de bloc ou une ligne vide)
    const buf = [];
    while (i < lignes.length) {
      const l2 = lignes[i];
      if (/^\s*$/.test(l2) || /^\s*```/.test(l2) || /^\s*#{1,6}\s/.test(l2) ||
          /^\s*>\s?/.test(l2) || /^\s*(?:[-*•·]|\d+\.)\s+/.test(l2) ||
          /^\s*(?:---+|\*\*\*+)\s*$/.test(l2) || estLigneTableau(l2)) break;
      buf.push(l2.trim());
      i++;
    }
    if (buf.length) out.push("<p>" + buf.map(rendreInline).join("<br>") + "</p>");
  }
  return out.join("\n");
}


"""

PAGE_HTML = r"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<link rel="icon" href="data:,">
<title>__TITRE__</title>
<style>
  body { font-family: system-ui, sans-serif; background: #10151f; color: #e8e8e8; margin: 0; }
  header { position: sticky; top: 0; background: #16203a; padding: 10px 16px; border-bottom: 1px solid #2c3a5e; }
  h1 { font-size: 16px; margin: 0 0 6px; }
  #tour { background: #e94560; color: white; padding: 2px 10px; border-radius: 10px; font-size: 13px; margin-left: 6px; }
  #roster { display: flex; flex-wrap: wrap; gap: 6px; }
  .roster-chip { background: #1f2c4d; border: 1px solid #3a4c7d; border-radius: 12px; padding: 3px 10px; font-size: 12px; }
  #chat { max-width: 900px; margin: 16px auto; padding: 0 12px 80px; }
  .bulle { background: #1b2333; border-radius: 12px; padding: 10px 14px; margin: 10px 0; border-left: 3px solid #00adb5; }
  .bulle .entete { font-size: 12px; color: #9aa3b5; margin-bottom: 4px; }
  .bulle .nom { font-weight: bold; color: #00adb5; }
  .texte { white-space: normal; line-height: 1.5; overflow-wrap: break-word; }
.texte p { margin: 0 0 8px; }
  .texte h1, .texte h2, .texte h3, .texte h4, .texte h5, .texte h6 { margin: 12px 0 6px; color: #e8e8e8; }
  .texte h1 { font-size: 17px; } .texte h2 { font-size: 16px; } .texte h3 { font-size: 15px; }
  .texte h4, .texte h5, .texte h6 { font-size: 14px; }
  .texte strong, .texte b { font-weight: 600; }
  .texte ul, .texte ol { margin: 4px 0 8px; padding-left: 22px; }
  .texte pre { background: #10151f; border: 1px solid #2c3a5e; border-radius: 6px;
               padding: 8px 10px; overflow-x: auto; font-size: 12px; margin: 8px 0; }
  .texte code { background: #10151f; border-radius: 4px; padding: 1px 5px; font-size: 12px; }
  .texte pre code { background: none; padding: 0; }
  .texte table { border-collapse: collapse; margin: 8px 0; display: block;
                 overflow-x: auto; max-width: 100%; font-size: 13px; }
  .texte th, .texte td { border: 1px solid #3a4c7d; padding: 4px 8px;
                         text-align: left; vertical-align: top; }
  .texte th { background: #1f2c4d; color: #ffd369; font-weight: 600; }
  .texte tr:nth-child(even) td { background: #17203a; }
  .texte blockquote { border-left: 3px solid #3a4c7d; margin: 8px 0;
                      padding: 2px 10px; color: #9aa3b5; }
  .texte a { color: #00adb5; }
  .texte hr { border: 0; border-top: 1px solid #2c3a5e; margin: 10px 0; }

  .curseur { animation: clignote 0.9s infinite; }
  @keyframes clignote { 50% { opacity: 0; } }
  .reflechit { color: #ffd369; font-size: 13px; }
  .msg-sys { font-size: 13px; padding: 6px 10px; margin: 8px 0; border-radius: 8px; }
  .msg-invitation { background: #1b2a4a; color: #9fc5ff; }
  .msg-verification { background: #1d3a1d; color: #8be28b; font-family: monospace; }
  .msg-incident { background: #4a1b1b; color: #ff9b9b; }
  .msg-labo { background: #2a1d3a; color: #c9a8ff; font-family: monospace; }
  .lien-rapport { color: #ffd369; font-size: 13px; margin-left: 12px; text-decoration: none; border: 1px solid #ffd369; padding: 3px 10px; border-radius: 12px; vertical-align: middle; }
  .lien-rapport:hover { background: #ffd369; color: #10151f; }
  #choix-session, #choix-theme { background: #1f2c4d; color: #e8e8e8; border: 1px solid #3a4c7d; border-radius: 6px; padding: 3px 6px; font-size: 13px; margin-left: 10px; }
  #btn-stop-serie { background: #7d2b2b; color: #ffe8e8; border: 1px solid #a34c4c; border-radius: 6px; padding: 3px 10px; font-size: 13px; margin-left: 10px; cursor: pointer; }
  #btn-stop-serie:hover { background: #9d3838; }
  #bloc-mission { max-width: 900px; margin: 10px auto 0; padding: 0 12px; }
  #bloc-mission summary { cursor: pointer; font-size: 13px; color: #9aa3b5; }
  #bloc-mission summary:hover { color: #e8e8e8; }
  #mission-texte { white-space: normal; font-size: 13px; color: #c7cddb; background: #1b2333; border-radius: 8px; padding: 10px 14px; margin-top: 6px; line-height: 1.5; }
  #bloc-retour { max-width: 900px; margin: 16px auto 40px; padding: 0 12px; }
  #bloc-retour form { display: flex; gap: 8px; align-items: flex-end; }
  #bloc-retour input { flex: 1; padding: 8px 10px; font-size: 14px; background: #1b2333;
                      color: #e8e8e8; border: 1px solid #3a4c7d; border-radius: 6px; }
  #bloc-retour button { background: #00adb5; color: #10151f; border: 0; padding: 8px 14px;
                        border-radius: 6px; font-size: 14px; cursor: pointer; white-space: nowrap; }
  #retour-label { display: block; font-size: 13px; color: #9aa3b5; margin: 0 0 6px; }
</style>
</head>
<body>
<header>
  <h1>__TITRE__ <span id="tour"></span><a id="lien-rapport" href="/rapport" target="_blank" rel="noopener" class="lien-rapport" style="display:__RAPPORT_VISIBLE__">📄 Rapport de session</a>
    <a href="/dossier?type=synthese__THEME_PARAM__" target="_blank" rel="noopener" class="lien-rapport">🧠 Synthèse technique</a>
    <a href="/dossier?type=banalise__THEME_PARAM__" target="_blank" rel="noopener" class="lien-rapport">📖 Synthèse banalisée</a>
    <select id="choix-theme" title="Thème du forum — la liste des sessions suit le thème">__OPTIONS_THEMES__</select>
    <select id="choix-session" title="Session à afficher — rejeu depuis logs/evenements_*.jsonl">__OPTIONS_SESSIONS__</select>
    <button id="btn-stop-serie" title="Arrêter la série/session en cours du laboratoire (pose le drapeau STOP et termine le process)">⏹ Stop série</button></h1>
  <div id="roster"></div>
</header>
<div id="bloc-mission" style="display:none"><details><summary>📋 Mission de la session</summary><div id="mission-texte" class="texte"></div></details></div>
<div id="chat"></div>
<div id="bloc-retour">
  <label id="retour-label" for="champ-retour">Retour à l'Orchestrateur — relu au lancement de la prochaine session :</label>
  <form method="POST" action="/retour">
    <input type="text" id="champ-retour" name="retour" placeholder="ex. : creusez le canal éditeurs B2B français avant la fin de semaine" maxlength="500">
    <button type="submit">Envoyer</button>
  </form>
</div>
<script>
const chat = document.getElementById("chat");
const zoneRoster = document.getElementById("roster");
const badgeTour = document.getElementById("tour");
let enCours = {};          // agent -> { bulle, texteEl }
let compteRebours = {};    // agent -> intervalle du compte à rebours de patience

function creer(tag, classe, parent) {
  const e = document.createElement(tag);
  if (classe) e.className = classe;
  if (parent) parent.appendChild(e);
  return e;
}

function afficherRoster(agents) {
  zoneRoster.innerHTML = "";
  (agents || []).forEach(a => {
    const puce = creer("span", "roster-chip", zoneRoster);
    puce.textContent = a.nom + " — " + a.modele;
  });
}

// La mission arrive dans les événements « snapshot » et « session_start »
// (champ ev.mission) mais n'était affichée nulle part — repliable pour ne
// pas alourdir l'en-tête, le titre __TITRE__ en donne déjà le résumé.
function afficherMission(texte) {
  document.getElementById("mission-texte").innerHTML = rendreMarkdown(texte || "");
  document.getElementById("bloc-mission").style.display = texte ? "" : "none";
}

// Le lien « Rapport de session » doit pointer sur l'archive de LA session
// affichée (live ou rejouée), pas toujours sur /rapport (= dernier
// rapport.md écrasé à chaque session). archive vient de ev.archive
// (événement session_end, cf. forum.py) ; absent pour les sessions
// rejouées enregistrées avant ce correctif — dans ce cas, pas de lien
// plutôt qu'un lien silencieusement faux vers la mauvaise mission.
function lienRapport(archive) {
  const theme = new URLSearchParams(location.search).get("theme");
  const t = theme ? "&theme=" + encodeURIComponent(theme) : "";
  if (archive) return "/rapport?archive=" + encodeURIComponent(archive) + t;
  const enConsultation = new URLSearchParams(location.search).get("session");
  return enConsultation ? null : "/rapport" + (theme ? "?theme=" + encodeURIComponent(theme) : "");
}

function formaterHeure(horodatage) {
  // 18/11/2026 : horodatage ISO 8601 UTC (forum.py::emettre) -> heure locale
  // du navigateur, pas de conversion manuelle de fuseau nécessaire.
  // 19/11/2026 : date affichée en plus de l'heure quand l'événement n'est
  // pas du jour (rejeu d'une session ancienne).
  if (!horodatage) return "";
  const d = new Date(horodatage);
  if (isNaN(d)) return "";
  const memeJour = d.toDateString() === new Date().toDateString();
  return (memeJour ? "" : d.toLocaleDateString() + " ") + d.toLocaleTimeString();
}

function bulleAgent(agent, modele, horodatage) {
  const bulle = creer("div", "bulle", chat);
  const entete = creer("div", "entete", bulle);
  const nom = creer("span", "nom", entete);
  nom.textContent = agent;
  entete.append(" — " + modele);
  const heure = formaterHeure(horodatage);
  if (heure) {
    const span = creer("span", "heure", entete);
    span.textContent = " — " + heure;
  }
  const texteEl = creer("div", "texte", bulle);
  return { bulle, texteEl };
}

// Effet machine à écrire : ajoute le texte caractère par caractère.
// Renderer markdown minimal pour la page de débat du forum.
// Sécurité : le texte est TOUJOURS échappé en HTML avant conversion
// (les contributions viennent de modèles LLM, servies sur Internet).

__JS_MARKDOWN__

function taper(texteEl, texte) {
  let i = 0;
  const curseur = creer("span", "curseur", texteEl);
  curseur.textContent = "▌";
  const minuterie = setInterval(() => {
    texteEl.insertBefore(document.createTextNode(texte[i]), curseur);
    i++;
    if (i >= texte.length) {
      clearInterval(minuterie);
      curseur.remove();
      texteEl.innerHTML = rendreMarkdown(texte);   // rendu markdown en fin d'affichage
    }
  }, 16);
  return minuterie;
}

function indiquerReflexion(agent, texte) {
  const info = enCours[agent];
  if (!info) return;
  clearInterval(compteRebours[agent]);
  info.texteEl.innerHTML = '<span class="reflechit">' + texte + '</span>';
}

function messageSysteme(classe, texte, horodatage) {
  const m = creer("div", "msg-sys " + classe, chat);
  const heure = formaterHeure(horodatage);
  m.textContent = heure ? "[" + heure + "] " + texte : texte;
  defiler();
}

function defiler() { chat.scrollTop = chat.scrollHeight; }

function gerer(ev) {
  switch (ev.type) {
    case "snapshot":
      // Connexion (ou reconnexion) : on repart d'un état propre, puis
      // le flux live prend le relais à partir de l'index courant.
      chat.innerHTML = "";
      enCours = {};
      compteRebours = {};
      afficherRoster(ev.roster || []);
      afficherMission(ev.mission || "");
      // Le lien rapport suit l'état du bus : visible s'il existe un rapport
      // ET qu'on sache lequel (cf. lienRapport), masqué au début d'une
      // session suivante.
      {
        const lien = document.getElementById("lien-rapport");
        const href = ev.rapport ? lienRapport(ev.archive) : null;
        lien.style.display = href ? "" : "none";
        if (href) lien.href = href;
      }
      if (ev.tour) badgeTour.textContent = "— Tour " + ev.tour;
      (ev.contributions || []).forEach(c => {
        const { texteEl } = bulleAgent(c.agent, c.modele);
        texteEl.innerHTML = rendreMarkdown(c.texte);   // passé : affiché d'un bloc, rendu markdown
      });
      (ev.messages || []).forEach(m => messageSysteme(m.classe, m.texte, m.horodatage));
      (ev.en_cours || []).forEach(a => {
        const { texteEl } = bulleAgent(a.agent, a.modele);
        texteEl.innerHTML = '<span class="reflechit">réfléchit…</span>';
        enCours[a.agent] = { texteEl };
      });
      break;

    case "session_start":
      afficherRoster(ev.roster || []);
      afficherMission(ev.mission || "");
      // Nouvelle session : le rapport précédent est en cours d'écrasement.
      document.getElementById("lien-rapport").style.display = "none";
      break;

    case "tour_start": {
      const heure = formaterHeure(ev.horodatage);
      badgeTour.textContent = "— Tour " + ev.tour + (heure ? " (" + heure + ")" : "");
      break;
    }

    case "agent_start": {
      const { texteEl } = bulleAgent(ev.agent, ev.modele, ev.horodatage);
      texteEl.innerHTML = '<span class="reflechit">réfléchit…</span>';
      enCours[ev.agent] = { texteEl };
      break;
    }

    case "agent_wait": {
      // Rejeu depuis un fichier de session : pas de compte à rebours fantôme
      // pour des pauses déjà terminées.
      if (ev.rejouer) break;
      // Pause (ex. patience Pollinations) : indicateur + compte à rebours.
      indiquerReflexion(ev.agent, ev.raison + "…");
      let restant = ev.secondes || 0;
      compteRebours[ev.agent] = setInterval(() => {
        restant -= 1;
        if (restant > 0) {
          indiquerReflexion(ev.agent, ev.raison + "… " + restant + " s");
        } else {
          clearInterval(compteRebours[ev.agent]);
          indiquerReflexion(ev.agent, ev.raison + "…");
        }
      }, 1000);
      break;
    }

    case "agent_chunk": {
      const info = enCours[ev.agent];
      if (!info) return;
      clearInterval(compteRebours[ev.agent]);
      // Rejeu depuis un fichier de session : affichage instantané — l'effet
      // machine à écrire n'a de sens que pour le flux en direct.
      if (ev.rejouer) { info.texteEl.innerHTML = rendreMarkdown(ev.texte); break; }
      if (info.tapeur) clearInterval(info.tapeur);
      info.texteEl.innerHTML = "";
      info.tapeur = taper(info.texteEl, ev.texte);
      break;
    }

    case "agent_end":
      delete enCours[ev.agent];
      break;

    case "invitation": {
      let texte = ev.de + " invite « " + ev.role + " » (" + ev.modele + ") — " + ev.statut;
      if (ev.raison) texte += " : " + ev.raison;
      messageSysteme("msg-invitation", texte, ev.horodatage);
      if (ev.statut === "acceptee") {
        const puce = creer("span", "roster-chip", zoneRoster);
        puce.textContent = ev.role + " — " + ev.modele;
      }
      break;
    }

    case "verification":
      messageSysteme("msg-verification", ev.ressource + " → [" + ev.statut + "]", ev.horodatage);
      break;

    case "incident":
      messageSysteme("msg-incident", (ev.agent ? ev.agent + " — " : "") + ev.message, ev.horodatage);
      break;

    case "session_end":
      messageSysteme("msg-verification", "Session terminée — rapport : " + ev.rapport, ev.horodatage);
      // Lien vers le rapport (servi par admin.py sur /rapport, scopé par
      // ?archive= à l'archive de CETTE session — cf. lienRapport). Ne pas
      // utiliser ev.rapport comme URL : le chemin servi est un nom interne,
      // pas une URL publique.
      {
        const lien = document.getElementById("lien-rapport");
        const href = lienRapport(ev.archive);
        lien.style.display = href ? "" : "none";
        if (href) lien.href = href;
      }
      break;

    case "hypothese_proposee":
      messageSysteme("msg-labo",
        `${ev.agent} propose l'hypothèse ${ev.hypothese_id} : ${(ev.enonce || "").slice(0, 160)}`,
        ev.horodatage);
      break;

    case "experience_executee":
      messageSysteme("msg-labo",
        `${ev.agent} exécute ${ev.script} → ${ev.succes ? "succès" : "échec"}${ev.validite ? " — validité : " + ev.validite : ""} (${ev.dossier || ""})`,
        ev.horodatage);
      break;

    case "code_candidat_rejete":
      messageSysteme("msg-incident",
        (ev.agent ? ev.agent + " — " : "") + "code généré rejeté au contrôle : " + (ev.raisons || []).join(" | "),
        ev.horodatage);
      break;

    case "soumission_incompatible":
      messageSysteme("msg-incident",
        (ev.agent ? ev.agent + " — " : "") + "soumission refusée avant exécution (plan incompatible avec le script) : " + (ev.raisons || []).join(" | "),
        ev.horodatage);
      break;

    case "developpement_execute":
      messageSysteme("msg-labo",
        `${ev.agent} soumet du code neuf → ${ev.succes ? "exécuté avec succès" : "échec"}${ev.executions ? " — exécutions abouties : " + ev.executions : ""} (${ev.dossier || ""})`,
        ev.horodatage);
      break;

    case "fait_interface_verifie":
      messageSysteme("msg-labo",
        `${ev.agent} vérifie un fait d'interface (${ev.question}) — réponse canonique : ${ev.reponse}`,
        ev.horodatage);
      break;

    case "enseignement_propose":
      messageSysteme("msg-labo",
        `${ev.agent} enregistre un enseignement [${ev.categorie}] : ${(ev.enonce || "").slice(0, 160)}`,
        ev.horodatage);
      break;
  }
  defiler();
}

// Choix de thème : recharge avec ?theme= — les sessions sont propres à
// chaque thème, on retire donc ?session=.
const choixTheme = document.getElementById("choix-theme");
choixTheme.addEventListener("change", () => {
  const parametres = new URLSearchParams(location.search);
  parametres.set("theme", choixTheme.value);
  parametres.delete("session");
  location.search = parametres.toString();
});

// Choix de session (rejeu) : recharge la page avec ?session= (ou sans, pour
// le flux live) en conservant les autres paramètres (?theme= notamment).
const choixSession = document.getElementById("choix-session");
choixSession.addEventListener("change", () => {
  const parametres = new URLSearchParams(location.search);
  if (choixSession.value) parametres.set("session", choixSession.value);
  else parametres.delete("session");
  location.search = parametres.toString();
});

// Bouton Stop série (23/11/2026) : POST /stop-serie (même porte que
// /retour — le token de la page). Pose le drapeau STOP et termine le
// forum.py en cours ; l'enchaîneur s'arrête au plus tard avant la mission
// suivante.
const btnStopSerie = document.getElementById("btn-stop-serie");
btnStopSerie.addEventListener("click", () => {
  if (!confirm("Arrêter la série/session en cours du laboratoire ? " +
               "La mission en cours produira un rapport partiel.")) return;
  fetch("/stop-serie", {method: "POST",
        headers: {"Content-Type": "application/x-www-form-urlencoded"},
        body: "x=1"})
    .then((r) => r.json())
    .then((d) => alert("Arrêt : " + JSON.stringify(d)))
    .catch((e) => alert("Échec de l'arrêt : " + e));
});

const source = new EventSource("__EVENTSOURCE__");
source.onmessage = (e) => {
  try { gerer(JSON.parse(e.data)); } catch (err) { /* événement illisible : ignoré */ }
};
// EventSource se reconnecte tout seul si le flux est interrompu.
</script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# File d'événements partagée (thread-safe)
# ---------------------------------------------------------------------------


class BusLive:
    """File d'événements entre le forum (thread principal) et les clients SSE.

    - emettre() : appelée par le forum ; ajoute l'événement à l'historique,
      met à jour l'état « instantané » et réveille les clients.
    - abonnement() : appelée à la connexion d'un navigateur ; renvoie
      l'instantané de l'état actuel + l'index du flux à partir duquel
      suivre (les événements déjà passés ne sont donc pas rejoués en double).
    - suivant() : renvoie l'événement n° index, en attendant jusqu'à
      `timeout` secondes ; None si rien n'arrive (le client envoie un ping)."""

    def __init__(self):
        self._cond = threading.Condition()
        self._evenements = []
        self.etat = {"roster": [], "mission": "", "tour": 0, "tours": 0,
                     "simulation": False, "contributions": [], "messages": [],
                     "en_cours": [], "rapport": "", "archive": ""}

    def emettre(self, type_evenement, **donnees):
        with self._cond:
            ev = {"type": type_evenement, **donnees}
            self._evenements.append(ev)
            self._maj_etat(ev)
            self._cond.notify_all()

    def _maj_etat(self, ev):
        """Maintient l'état courant, utilisé pour l'instantané des nouveaux clients."""
        t = ev["type"]
        if t == "session_start":
            self.etat["roster"] = list(ev.get("roster") or [])
            self.etat["mission"] = ev.get("mission", "")
            self.etat["tours"] = ev.get("tours", 0)
            self.etat["simulation"] = bool(ev.get("simulation"))
            # Nouvelle session : le rapport précédent est en cours d'écrasement.
            self.etat["rapport"] = ""
            self.etat["archive"] = ""
        elif t == "tour_start":
            self.etat["tour"] = ev.get("tour", 0)
        elif t == "agent_start":
            self.etat["en_cours"].append({"agent": ev.get("agent"),
                                          "modele": ev.get("modele"),
                                          "tour": ev.get("tour"), "texte": ""})
        elif t == "agent_chunk":
            for a in self.etat["en_cours"]:
                if a["agent"] == ev.get("agent"):
                    a["texte"] = ev.get("texte", "")
        elif t == "agent_end":
            nom = ev.get("agent")
            termines = [a for a in self.etat["en_cours"] if a["agent"] == nom]
            self.etat["en_cours"] = [a for a in self.etat["en_cours"] if a["agent"] != nom]
            self.etat["contributions"].extend(termines)
        elif t == "invitation":
            texte = (f"{ev.get('de')} invite « {ev.get('role')} » ({ev.get('modele')}) "
                     f"— {ev.get('statut')}")
            if ev.get("raison"):
                texte += f" : {ev.get('raison')}"
            self.etat["messages"].append({"classe": "msg-invitation", "texte": texte,
                                          "horodatage": ev.get("horodatage")})
            if ev.get("statut") == "acceptee":
                self.etat["roster"].append({"nom": ev.get("role"),
                                            "modele": ev.get("modele")})
        elif t == "verification":
            self.etat["messages"].append({
                "classe": "msg-verification",
                "texte": f"{ev.get('ressource')} → [{ev.get('statut')}]",
                "horodatage": ev.get("horodatage")})
        elif t == "incident":
            prefixe = f"{ev.get('agent')} — " if ev.get("agent") else ""
            self.etat["messages"].append({
                "classe": "msg-incident", "texte": prefixe + str(ev.get("message", "")),
                "horodatage": ev.get("horodatage")})
        elif t == "hypothese_proposee":
            self.etat["messages"].append({
                "classe": "msg-labo",
                "texte": f"{ev.get('agent')} propose l'hypothèse {ev.get('hypothese_id')} : "
                         f"{str(ev.get('enonce', ''))[:160]}",
                "horodatage": ev.get("horodatage")})
        elif t == "experience_executee":
            self.etat["messages"].append({
                "classe": "msg-labo",
                "texte": f"{ev.get('agent')} exécute {ev.get('script')} → "
                         f"{'succès' if ev.get('succes') else 'échec'} ({ev.get('dossier', '')})",
                "horodatage": ev.get("horodatage")})
        elif t == "developpement_execute":
            self.etat["messages"].append({
                "classe": "msg-labo",
                "texte": f"{ev.get('agent')} soumet du code neuf → "
                         f"{'exécuté avec succès' if ev.get('succes') else 'échec'} "
                         f"({ev.get('dossier', '')})",
                "horodatage": ev.get("horodatage")})
        elif t == "enseignement_propose":
            self.etat["messages"].append({
                "classe": "msg-labo",
                "texte": f"{ev.get('agent')} enregistre un enseignement "
                         f"[{ev.get('categorie')}] : {str(ev.get('enonce', ''))[:160]}",
                "horodatage": ev.get("horodatage")})
        elif t == "session_end":
            # Rapport disponible : le lien de la page devient visible.
            self.etat["rapport"] = ev.get("rapport", "")
            self.etat["archive"] = ev.get("archive", "")

    def abonnement(self):
        """(index_de_départ, instantané) pour un nouveau client."""
        with self._cond:
            index = len(self._evenements)
            instantane = {"type": "snapshot", **copy.deepcopy(self.etat)}
            return index, instantane

    def suivant(self, index, timeout=15):
        """Attend l'événement n° index. None si rien n'arrive avant `timeout` s."""
        with self._cond:
            fin = time.time() + timeout
            while index >= len(self._evenements):
                restant = fin - time.time()
                if restant <= 0:
                    return None
                self._cond.wait(timeout=restant)
            return self._evenements[index]


# ---------------------------------------------------------------------------
# Serveur HTTP minimal
# ---------------------------------------------------------------------------


TITRE_DEFAUT = "Forum multi-agents"


def _markdown_vers_html(markdown, theme="labo-autonome"):
    """Rendu markdown MINIMAL côté serveur (23/11/2026) : titres, listes,
    tableaux, gras, code, hr, paragraphes — plus aucune dépendance au JS du
    navigateur (les pages dossier s'affichaient en texte quand le JS ou le
    cache faisait défaut)."""
    import html as _html
    lignes = markdown.split("\n")
    out = []
    i = 0
    def inline(s):
        s = _html.escape(s)
        s = s.replace("**", "<strong>", 1).replace("**", "</strong>", 1)
        while "**" in s:
            s = s.replace("**", "<strong>", 1).replace("**", "</strong>", 1)
        s = s.replace("`", "<code>", 1)
        while "`" in s:
            s = s.replace("`", "</code>", 1)
        return s
    while i < len(lignes):
        l = lignes[i]
        # 07/12/2026 (demande Christophe) : image seule sur sa ligne —
        # ![légende](nom.svg) résolue vers la route fichier du thème.
        m_img = __import__("re").match(
            r"^!\[([^\]]*)\]\(([A-Za-z0-9._-]+\.svg)\)\s*$", l)
        if m_img:
            alt, nom = m_img.group(1), m_img.group(2)
            out.append(
                f'<figure style="margin:18px 0">'
                f'<img src="/dossier?type=fichier&nom={nom}&theme={theme}" '
                f'alt="{_html.escape(alt)}" style="max-width:100%;'
                f'border:1px solid #33406b;border-radius:6px">'
                f'<figcaption style="color:#9aa5bc;font-size:14px">'
                f'{_html.escape(alt)}</figcaption></figure>')
            i += 1
            continue
        m = __import__("re").match(r"^(#{1,6})\s+(.*)$", l)
        if m:
            n = len(m.group(1))
            out.append(f"<h{n}>{inline(m.group(2))}</h{n}>")
            i += 1
            continue
        if l.strip() and l.lstrip().startswith(("|",)):
            bloc = []
            while i < len(lignes) and "|" in lignes[i]:
                bloc.append(lignes[i]); i += 1
            if len(bloc) >= 2:
                cellules = [c.strip() for c in bloc[0].strip("|").split("|")]
                out.append("<table><thead><tr>" + "".join(
                    f"<th>{inline(c)}</th>" for c in cellules) + "</tr></thead>")
                for ligne in bloc[1:]:
                    if __import__("re").match(r"^[\s|:\-]+$", ligne.strip()):
                        out.append("<tbody>")
                        continue
                    cs = [c.strip() for c in ligne.strip("|").split("|")]
                    out.append("<tr>" + "".join(
                        f"<td>{inline(c)}</td>" for c in cs) + "</tr>")
                out.append("</tbody></table>")
                continue
        if l.strip() and l.lstrip()[0] in "-*•":
            items = []
            while i < len(lignes) and lignes[i].strip() and lignes[i].lstrip()[0] in "-*•":
                items.append("<li>" + inline(lignes[i].lstrip()[1:].strip()) + "</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        if __import__("re").match(r"^\s*(-{3,}|\*{3,})\s*$", l):
            out.append("<hr>"); i += 1
            continue
        if not l.strip():
            i += 1
            continue
        out.append("<p>" + inline(l.strip()) + "</p>")
        i += 1
    return "\n".join(out)


def page_dossier(titre, markdown, theme="labo-autonome"):
    """Page autonome des dossiers vivants (23/11/2026) : même rendu
    markdown que la page de débat, sans bus ni événements.
    theme (07/12/2026) : les images ![alt](nom.svg) du dossier sont
    résolues vers la route /dossier?type=fichier du MÊME thème."""
    return r"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<link rel="icon" href="data:,">
<title>__TITRE__</title>
<style>
/* Lisibilité (25/11/2026, demande Christophe) : police plus légère,
   interligne aéré, contrastes adoucis. */
body { background: #141926; color: #d7dce6;
       font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
       font-weight: 400; font-size: 17px; letter-spacing: 0.01em;
       -webkit-font-smoothing: antialiased; text-rendering: optimizeLegibility;
       max-width: 900px; margin: 24px auto; padding: 0 20px; line-height: 1.7; }
a { color: #4fc3d7; }
h1, h2, h3 { font-weight: 600; color: #eef1f7; line-height: 1.3; }
h1 { font-size: 1.5em; border-bottom: 1px solid #33406b; padding-bottom: 10px; }
h2 { font-size: 1.25em; margin-top: 28px; }
h3 { font-size: 1.08em; margin-top: 20px; }
strong, b { font-weight: 600; color: #eef1f7; }
p { margin: 10px 0; }
ul, ol { margin: 8px 0; padding-left: 26px; }
li { margin: 5px 0; }
table { border-collapse: collapse; margin: 14px 0; width: 100%; font-size: 15px; }
th, td { border: 1px solid #33406b; padding: 6px 10px; text-align: left; }
th { background: #1e2a4a; color: #eef1f7; font-weight: 500; }
pre { background: #1b2233; padding: 12px; overflow-x: auto; font-size: 14px;
      line-height: 1.5; border-radius: 4px; }
code { background: #1b2233; padding: 1px 5px; border-radius: 3px;
       font-size: 0.9em; }
blockquote { border-left: 3px solid #33406b; margin: 10px 0; padding: 2px 0 2px 14px;
             color: #9aa5bc; }
hr { border: 0; border-top: 1px solid #33406b; margin: 20px 0; }
</style>
</head>
<body>
<p><a href="/">&larr; retour à la page de débat</a></p>
<div id="contenu" class="texte">__MARKDOWN_RENDU__</div>
</body>
</html>
""".replace("__TITRE__", titre).replace(
        "__MARKDOWN_RENDU__", _markdown_vers_html(markdown, theme=theme))


def page_html(titre=None, theme=None, session=None, sessions=None, themes=None):
    """Page de débat avec son titre. Le titre vient de la clé « titre » de
    config.yaml (déduite de la mission, cf. admin.py) ; à défaut, un libellé
    neutre — jamais un titre codé en dur qui contredirait la mission.

    `theme` (20/10/2026) : nom du thème — la page porte alors ?theme= sur ses
    URLs internes (/events, /rapport, /retour) et un badge dans l'en-tête,
    pour que chaque thème suive son propre flux. Absent (forum.py --live,
    usage historique) : URLs inchangées.

    `session` (optionnel) : identifiant d'une session dont les événements
    sont rejoués depuis logs/evenements_<id>.jsonl (paramètre ?session= de
    l'URL) au lieu du flux live. Sans lui, /events reste le bus en mémoire.

    `sessions` : sessions proposées dans le menu déroulant de la page,
    entrées {id, label} (construites par l'appelant depuis
    logs/evenements_*.jsonl).

    Le lien vers le rapport est masqué dans le HTML initial (le snapshot SSE
    rétablit l'état réel juste après — sans ça, un rechargement de page
    ferait clignoter le lien avant l'arrivée du snapshot)."""
    parametres = []
    if session:
        parametres.append(f"session={quote(session)}")
    if theme:
        parametres.append(f"theme={theme}")
    flux = "/events" + ("?" + "&".join(parametres) if parametres else "")
    corps = PAGE_HTML.replace("__JS_MARKDOWN__", JS_MARKDOWN)
    corps = corps.replace("__TITRE__", html.escape(titre or TITRE_DEFAUT))
    corps = corps.replace("__EVENTSOURCE__", flux)
    options = [f'<option value=""{" selected" if not session else ""}>'
               '— flux live —</option>']
    for entree in (sessions or []):
        identifiant = entree["id"]
        libelle = entree.get("label") or identifiant
        selection = " selected" if identifiant == session else ""
        options.append(f'<option value="{html.escape(identifiant)}"'
                       f'{selection}>{html.escape(libelle)}</option>')
    corps = corps.replace("__OPTIONS_SESSIONS__", "".join(options))
    options_theme = []
    for nom in (themes or []):
        selection = " selected" if nom == theme else ""
        options_theme.append(f'<option value="{html.escape(nom)}"'
                             f'{selection}>{html.escape(nom)}</option>')
    corps = corps.replace("__OPTIONS_THEMES__", "".join(options_theme))
    corps = corps.replace("__THEME_PARAM__",
                          f"&theme={quote(theme)}" if theme else "")
    if theme:
        corps = corps.replace('action="/retour"',
                              f'action="/retour?theme={theme}"')
        corps = corps.replace('href="/rapport"',
                              f'href="/rapport?theme={theme}"')
        badge = (f'<span class="roster-chip" id="theme-badge" '
                 f'title="thème du forum">thème : {html.escape(theme)}</span>')
        corps = corps.replace('<div id="roster"></div>',
                              badge + '<div id="roster"></div>')
    return corps.replace("__RAPPORT_VISIBLE__", "none")


class Gestionnaire(BaseHTTPRequestHandler):
    """- GET /        : la page HTML (statique, intégrée).
       - GET /events  : flux SSE des événements du forum.
       - le reste     : 404."""

    bus = None    # posé par demarrer_live() avant le premier démarrage
    titre = None  # idem : titre courant, lu dans config.yaml par l'appelant

    def do_GET(self):  # noqa: N802 (nom imposé par http.server)
        if self.path in ("/", "/index.html"):
            corps = page_html(self.titre).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(corps)))
            self.end_headers()
            self.wfile.write(corps)
        elif self.path == "/events":
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream; charset=utf-8")
            self.send_header("Cache-Control", "no-cache")
            self.end_headers()
            try:
                index, instantane = self.bus.abonnement()
                self._envoyer_ss_event(instantane)
                while True:
                    ev = self.bus.suivant(index, timeout=15)
                    if ev is None:
                        self.wfile.write(b": ping\n\n")  # keep-alive
                        self.wfile.flush()
                        continue
                    index += 1
                    self._envoyer_ss_event(ev)
            except (BrokenPipeError, ConnectionResetError, OSError):
                pass  # navigateur fermé : on libère la connexion
        else:
            self.send_response(404)
            self.end_headers()

    def _envoyer_ss_event(self, ev):
        donnees = json.dumps(ev, ensure_ascii=False)
        self.wfile.write(f"data: {donnees}\n\n".encode("utf-8"))
        self.wfile.flush()

    def log_message(self, *args):  # silence : pas de log par requête
        pass


def demarrer_live(port=PORT, titre=None):
    """Démarre le serveur web dans un thread d'arrière-plan (daemon) et renvoie
    le bus d'événements. Lève OSError si le port est déjà occupé — l'appelant
    (forum.py) se contente alors de continuer sans streaming."""
    bus = BusLive()
    Gestionnaire.bus = bus
    Gestionnaire.titre = titre
    serveur = ThreadingHTTPServer((HOTE, port), Gestionnaire)
    thread = threading.Thread(target=serveur.serve_forever, daemon=True,
                              name="live-server")
    thread.start()
    print(f"[live] Serveur démarré sur http://{HOTE}:{port} — flux SSE sur /events")
    return bus
