"""GPT Sol: exploratory CPU screen, complete saved RT-DETR curves only.

Run: uv run --no-project --with numpy python experiments/2026-11-28_intervention_regret.py
No fitting, interpolation, inference, bootstrap, or raw rematching.
"""
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'results/2026-11-28_intervention_regret'
ARMS = ('baseline', 'day_control', 'adaptation')
POPS = ('clear_day', 'night')


def main():
    spec = importlib.util.spec_from_file_location('saved_audit', ROOT / 'experiments/2026-11-28_threshold_decision.py')
    audit = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(audit)
    hashes, curves, reproduced = {}, {}, 0
    def read(path):
        hashes[str(path.relative_to(ROOT))] = hashlib.sha256(path.read_bytes()).hexdigest()
        return path
    for seed, folder in enumerate(('2026-11-26_local_rtdetr', '2026-11-27_rtdetr_seed1')):
        base = ROOT / 'results' / folder
        published = json.loads(read(base / 'results.json').read_text())
        for arm in ARMS:
            pub = published['arms'][arm if seed == 0 else f'seed1_main_{arm}']
            for pop in ('selection',) + POPS:
                with np.load(read(base / f'{arm}_{pop}_curve.npz')) as z:
                    c = {k: z[k].copy() for k in z.files}
                assert np.all(np.diff(c['thresholds']) < 0)
                assert all(np.all(np.diff(c[k]) >= 0) for k in ('recall', 'fppi'))
                assert c['recall'][-1] == pub['strata'][pop]['ceiling']['recall']
                curves[seed, arm, pop] = c
            for op in pub['operating_points'].values():
                if op['threshold'] is None:
                    continue
                for pop in POPS:
                    for k, v in audit.point(curves[seed, arm, pop], op['threshold']).items():
                        assert v == op['conditions'][pop][k]
                        reproduced += 1
            assert audit.oracle(curves[seed, arm, 'selection'], 1)['threshold'] == pub['operating_points']['source_fppi_1']['threshold']
    rows, summaries = [], []
    for budget in (.5, 1., 2.):
        utility = np.empty((2, 2, 3))
        for seed in range(2):
            for p, pop in enumerate(POPS):
                for a, arm in enumerate(ARMS):
                    pt = audit.oracle(curves[seed, arm, pop], budget)
                    assert pt['fppi'] <= budget
                    utility[seed, p, a] = pt['recall']
                    rows.append(dict(seed=seed, condition=pop, arm=arm, budget=budget, **pt))
        # Equal condition weights define a descriptive score, NOT pooled domains.
        fixed = int(np.argmax(utility.mean(axis=(0, 1))))
        oracle = utility.max(axis=2)
        regret = oracle - utility[:, :, fixed]
        # A fixed arm chosen on one seed and evaluated on the other: seed stability only.
        cross = []
        for train in range(2):
            chosen = int(np.argmax(utility[train].mean(axis=0)))
            cross.append(dict(selection_seed=train, evaluation_seed=1-train, arm=ARMS[chosen],
                              mean_regret=float((oracle[1-train]-utility[1-train, :, chosen]).mean())))
        summaries.append(dict(budget=budget, best_fixed_arm=ARMS[fixed],
                              mean_recall_by_arm=dict(zip(ARMS, utility.mean(axis=(0, 1)).tolist())),
                              winners_by_seed_condition=[[ARMS[i] for i in row] for row in utility.argmax(axis=2)],
                              regret_by_seed_condition=regret.tolist(), mean_regret=float(regret.mean()),
                              max_regret=float(regret.max()), seed_stability=cross))
    OUT.mkdir(parents=True, exist_ok=True)
    output = dict(researcher='GPT Sol', base='16d1e7a', exploratory=True, recall_units='fraction',
                  semantics='Condition-specific thresholds for EVERY arm; optimistic arm-selection opportunity bound; equal condition/seed descriptive weights',
                  reproduced_point_metrics=reproduced, input_sha256=hashes, rows=rows, summaries=summaries)
    (OUT / 'audit.json').write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps(summaries, indent=2))


if __name__ == '__main__':
    main()

