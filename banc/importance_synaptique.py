"""Modulation heuristique par crédit de descente sur le banc de la mission 005."""

import argparse
import csv
import hashlib
import itertools
import json
import platform
from pathlib import Path

import numpy as np

from interference_partage import cues_for, probes


ETA = 0.05
STRENGTHS = (0., .5, .9, 1.)
CHECKPOINTS = (0, 20, 100, 500, 2000)
ACQUISITION_TARGET = 1e-4


def learn_old(cues, targets, noise):
    weights = np.zeros((2, 4))
    credit = np.zeros_like(weights)
    for step, perturbation in enumerate(noise):
        i = step % 2
        x = cues[i] + perturbation
        residual = weights @ x - targets[i]
        gradient = np.outer(residual, x)
        delta = -ETA * gradient
        signed = gradient * delta
        assert np.all(signed <= 0)
        after = residual + delta @ x
        # Variation exacte de la perte du même exemple, terme quadratique inclus.
        np.testing.assert_allclose(
            .5 * (after @ after - residual @ residual),
            signed.sum() + .5 * np.linalg.norm(delta @ x) ** 2,
            rtol=0, atol=1e-15,
        )
        credit -= signed
        weights += delta
    assert not np.any(np.maximum(-credit, 0))
    return weights, credit


def normalize(score):
    peak = score.max()
    return score / peak if peak > 0 else np.zeros_like(score)


def measure(weights, cues, targets):
    z = cues @ weights.transpose(0, 2, 1)
    error = ((z - targets) ** 2).mean(axis=2)
    # Forme fermée de la sonde récurrente du banc, état initial nul.
    y = (1 - .75 ** 12) * np.tanh(z)
    correct = targets.argmax(axis=1)
    margin = y[:, np.arange(4), correct] - y[:, np.arange(4), 1 - correct]
    return np.stack([error[:, :2].mean(axis=1), error[:, 2:].mean(axis=1),
                     margin[:, :2].mean(axis=1), margin[:, 2:].mean(axis=1)], axis=1)


def trial(cues, targets, initial, arms):
    labels = [(name, strength, score) for name, score in arms
              for strength in ((0.,) if name == 'baseline' else STRENGTHS[1:])]
    factors = np.stack([1 - strength * score for _, strength, score in labels])
    weights = np.broadcast_to(initial, factors.shape).copy()
    readings = {0: measure(weights, cues, targets)}
    first_hit = np.where(readings[0][:, 1] <= ACQUISITION_TARGET, 0, -1)
    old_at_hit = np.where(first_hit == 0, readings[0][:, 0], np.nan)
    for step in range(1, 2001):
        i = 2 + (step - 1) % 2
        x = cues[i]
        gradient = (weights @ x - targets[i])[:, :, None] * x
        weights -= ETA * factors * gradient
        current = measure(weights, cues, targets)
        hit = (first_hit < 0) & (current[:, 1] <= ACQUISITION_TARGET)
        first_hit[hit] = step
        old_at_hit[hit] = current[hit, 0]
        if step in CHECKPOINTS:
            readings[step] = current
    assert np.isfinite(weights).all()
    return labels, readings, first_hit, old_at_hit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    out = parser.parse_args().out
    rows, scores = [], []
    for seed in [-1, *range(12)]:
        sigma = 0. if seed == -1 else .1
        noise = (np.zeros((1000, 4)) if seed == -1 else
                 np.random.default_rng(seed).normal(0, sigma, (1000, 4)))
        cues, targets, _ = cues_for(0.)
        initial, credit = learn_old(cues, targets, noise)
        displacement = abs(initial)  # point de départ nul
        importance = normalize(credit)
        net = normalize(displacement)
        if seed == -1:
            np.testing.assert_allclose(credit[0, 0], ETA * .25 / (1 - .95**2),
                                       rtol=0, atol=1e-14)
            np.testing.assert_array_equal(importance, net)
            np.testing.assert_allclose(measure(initial[None], cues, targets)[0, :2],
                                       [np.mean((probes(initial, cues)[0][:2] - targets[:2])**2),
                                        .125], rtol=0, atol=1e-15)
            permutations = []
            for indices in itertools.combinations(range(8), 2):
                assignment = np.zeros(8)
                assignment[list(indices)] = 1
                permutations.append(assignment)
        else:
            rng = np.random.default_rng(10000 + seed)
            # Échantillon avec remise de permutations uniformes des huit positions.
            permutations = [rng.permutation(importance.ravel()) for _ in range(32)]
        arms = [('baseline', np.zeros_like(initial)), ('credit', importance),
                ('deplacement', net)]
        for index, perm in enumerate(permutations):
            np.testing.assert_array_equal(np.sort(perm), np.sort(importance.ravel()))
            arms.append((f'perm_{index:02}', perm.reshape(2, 4)))
        scores.append(dict(seed=seed, sigma=sigma, initial=initial.tolist(),
                           credit=credit.tolist(), gradient_delta_sum=(-credit).tolist(),
                           deplacement=displacement.tolist(),
                           scores={name: score.tolist() for name, score in arms}))
        for overlap in ((0., .75) if seed == -1 else (.75,)):
            cues, targets, solution = cues_for(overlap)
            np.testing.assert_allclose(cues @ solution.T, targets, atol=1e-15)
            labels, readings, hit, old_at_hit = trial(cues, targets, initial, arms)
            if seed == -1:
                for values in readings.values():
                    np.testing.assert_array_equal(values[1:4], values[4:7])
            if overlap == 0.:
                np.testing.assert_allclose(readings[2000][:7, 0], readings[0][:7, 0])
            for step, values in readings.items():
                for i, (arm, strength, _) in enumerate(labels):
                    old, new, old_margin, new_margin = values[i]
                    rows.append(dict(seed=seed, sigma=sigma, overlap=overlap, arm=arm,
                                     strength=strength, step=step, old_mse=old, new_mse=new,
                                     old_margin=old_margin, new_margin=new_margin,
                                     first_hit_step=hit[i],
                                     old_mse_at_hit=old_at_hit[i] if hit[i] >= 0 else None))
    out.mkdir(parents=True, exist_ok=False)
    with (out / 'mesures.csv').open('w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    config = dict(eta=ETA, acquisition_mse=ACQUISITION_TARGET, strengths=STRENGTHS,
                  checkpoints=CHECKPOINTS, phase1_steps=1000, phase2_steps=2000,
                  python=platform.python_version(), numpy=np.__version__,
                  sha256={name: hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                          for name in ('importance_synaptique.py', 'interference_partage.py')})
    (out / 'configuration.json').write_text(json.dumps(config, indent=2) + '\n')
    (out / 'scores.json').write_text(json.dumps(scores, indent=2) + '\n')


if __name__ == '__main__':
    main()
