"""Reference implementation of the geometric gate used for PHerc. 0800.

A snapped node is confirmed when all of the following hold:
  |phi - kstar| <= 0.55, anisotropy >= 0.30, |gradient| >= 0.03,
  displacement <= 7 voxels.
Sheet switches are counted when the rounded winding index changes between
neighbouring valid nodes. See README.md and gate.json for the published
per-segment results (32,868 valid nodes, 93.32% weighted confirmation,
1 sheet switch = 0.003%).
"""
import json
import statistics

THRESHOLDS = dict(phi_tol=0.55, anisotropy_min=0.30, gradient_min=0.03,
                  displacement_max_vox=7.0)


def node_confirmed(phi, kstar, anisotropy, gradient, displacement_vox):
    return (abs(phi - kstar) <= THRESHOLDS['phi_tol']
            and anisotropy >= THRESHOLDS['anisotropy_min']
            and abs(gradient) >= THRESHOLDS['gradient_min']
            and displacement_vox <= THRESHOLDS['displacement_max_vox'])


def gate_segment(nodes):
    """nodes: iterable of dicts with phi, kstar, anisotropy, gradient,
    displacement_vox and winding (rounded sheet index)."""
    nodes = list(nodes)
    confirmed = [n for n in nodes if node_confirmed(
        n['phi'], n['kstar'], n['anisotropy'], n['gradient'],
        n['displacement_vox'])]
    switches = sum(1 for a, b in zip(nodes, nodes[1:])
                   if a['winding'] != b['winding'])
    disp = [n['displacement_vox'] for n in nodes]
    return {
        'valid_nodes': len(nodes),
        'confirmed_pct': round(100.0 * len(confirmed) / len(nodes), 2) if nodes else 0.0,
        'sheet_switches': switches,
        'median_displacement_vox': statistics.median(disp) if disp else None,
        'max_displacement_vox': max(disp) if disp else None,
    }


if __name__ == '__main__':
    with open('gate.json') as f:
        print(json.dumps(json.load(f)['totals'], indent=2))
