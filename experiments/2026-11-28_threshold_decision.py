"""GPT Sol: bounded exploratory frontier audit; no inference or policy fitting.

Run: uv run --no-project --with numpy --with matplotlib <this file>
Audits existing aggregate curves; does not rematch or refit uncertainty.
"""
import hashlib
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'results/2026-11-28_threshold_decision'


def point(c, t):
    ids = np.flatnonzero(c['thresholds'] >= t)
    return {k: float(c[k][ids[-1]]) if len(ids) else 0.0 for k in ('recall', 'fppi')}


def oracle(c, budget):
    ids = np.flatnonzero(c['fppi'] <= budget)
    if not len(ids):
        return dict(recall=0., fppi=0., threshold=None)
    i = ids[-1]  # lowest observed score, whole ties; same existing selector
    return {k: float(c[k][i]) for k in ('recall', 'fppi')} | {'threshold': float(c['thresholds'][i])}


def main():
    rows, hashes, checks = [], {}, 0
    for seed, folder in enumerate(('2026-11-26_local_rtdetr', '2026-11-27_rtdetr_seed1')):
        base = ROOT / 'results' / folder
        results = json.loads((base / 'results.json').read_text())
        curves = {}
        for arm in ('baseline', 'day_control', 'adaptation'):
            ar = results['arms'][arm if seed == 0 else f'seed1_main_{arm}']
            for pop in ('selection', 'clear_day', 'night'):
                path = base / f'{arm}_{pop}_curve.npz'
                hashes[str(path.relative_to(ROOT))] = hashlib.sha256(path.read_bytes()).hexdigest()
                with np.load(path) as z:
                    c = {k: z[k].copy() for k in z.files}
                assert np.all(np.diff(c['thresholds']) < 0)
                assert all(np.all(np.diff(c[k]) >= 0) for k in ('recall', 'fppi'))
                curves[arm, pop] = c
                assert c['recall'][-1] == ar['strata'][pop]['ceiling']['recall']
            for name, op in ar['operating_points'].items():
                if op['threshold'] is None:
                    continue
                for pop in ('clear_day', 'night'):
                    for k, v in point(curves[arm, pop], op['threshold']).items():
                        assert v == op['conditions'][pop][k], (seed, arm, name, pop, k)
                        checks += 1
            t = oracle(curves[arm, 'selection'], 1)['threshold']
            assert t == ar['operating_points']['source_fppi_1']['threshold']
            rows.append(dict(seed=seed, arm=arm, transferred=point(curves[arm, 'night'], t),
                             ceiling=float(curves[arm, 'night']['recall'][-1]),
                             oracle={str(b): oracle(curves[arm, 'night'], b) for b in (.5, 1., 2.)}))
            print(f'reproduced seed {seed} {arm}', flush=True)
        for row in rows:
            if row['seed'] == seed and row['arm'] == 'adaptation':
                row['day_control_oracle_at_adaptation_cost'] = oracle(curves['day_control', 'night'], row['transferred']['fppi'])
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'audit.json').write_text(json.dumps(dict(researcher='GPT Sol', exploratory=True, raw_rematch=False,
        reproduced_point_metrics=checks, input_sha256=hashes, rows=rows), indent=2) + '\n')
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.5), sharey=True)
    for seed, ax in enumerate(axes):
        folder = ('2026-11-26_local_rtdetr', '2026-11-27_rtdetr_seed1')[seed]
        for arm in ('baseline', 'day_control', 'adaptation'):
            with np.load(ROOT / 'results' / folder / f'{arm}_night_curve.npz') as c:
                keep = c['fppi'] <= 2
                line, = ax.step(c['fppi'][keep], c['recall'][keep], where='post', label=arm)
            row = next(r for r in rows if r['seed'] == seed and r['arm'] == arm)
            ax.scatter(row['transferred']['fppi'], row['transferred']['recall'], color=line.get_color(), s=24)
        ax.set(title=f'Seed {seed}', xlabel='Night false positives per image', xlim=(0, 2), ylim=(.3, .75))
        ax.axvline(1, color='gray', linestyle=':', linewidth=1)
        ax.grid(alpha=.2)
    axes[0].set_ylabel('Object recall (IoU 0.5)')
    axes[1].legend(fontsize=8)
    fig.suptitle('Exploratory night frontiers; dots: source-selected policy')
    fig.tight_layout()
    fig.savefig(OUT / 'frontiers.png', dpi=160)
    plt.close(fig)


if __name__ == '__main__':
    main()
