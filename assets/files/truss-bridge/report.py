"""Drawings and data export for the planar truss design.

Run analysis.py for calculations only, or analysis.py --export for plots,
CSV tables and a numerical Markdown summary in .report-preview/.
The published portfolio and its hand-edited figures are not overwritten.
"""

import csv
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Polygon, Rectangle
import numpy as np

from analysis import COL, DATA, E, G, GROUPS, W, Model, prop, secstr, unitmass

PROJECT_ROOT = Path(__file__).resolve().parents[3]
PREVIEW_ROOT = PROJECT_ROOT / '.report-preview'

plt.rcParams.update({
    'font.size': 10,
    'font.family': 'DejaVu Sans',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'figure.facecolor': 'white',
    'savefig.facecolor': 'white',
})


def save_figure(fig, name, image_dir):
    fig.savefig(image_dir / (name + '.png'), dpi=180,
                bbox_inches='tight', pad_inches=.15)
    plt.close(fig)


def set_drawing_axes(ax):
    ax.set_aspect('equal')
    ax.axis('off')


def draw_arrow(ax, x, y, dx, dy, color):
    ax.annotate(
        '',
        (x + dx, y + dy),
        (x, y),
        arrowprops=dict(arrowstyle='-|>', color=color, lw=1.5, mutation_scale=12))


def draw_dimension(ax, x1, y1, x2, y2, text, off=0.12):
    ax.annotate('', (x2, y2), (x1, y1), arrowprops=dict(arrowstyle='<->', color='#454545', lw=0.8))
    ax.text(
        (x1 + x2) / 2,
        (y1 + y2) / 2 + off,
        text,
        ha='center',
        va='bottom',
        fontsize=9,
        bbox=dict(fc='white', ec='none', pad=0.5))


def draw_supports(ax, model):
    for station in (0, model.n):
        x = station * model.dx
        ax.add_patch(Polygon([(x, 0), (x - 0.13, -0.23), (x + 0.13, -0.23)],
            closed=True,
            fc='white',
            ec='black',
            lw=1))
        if station:
            for v in [-0.07, 0.07]:
                ax.add_patch(plt.Circle((x + v, -0.28), 0.045, fc='white', ec='black'))
        ax.plot([x - 0.22, x + 0.22], [-0.34 if station else -0.24] * 2, color='black', lw=0.8)


def draw_truss(ax, model, colors=None, labels=False, support=True, ids=False):
    for i, (a, b, group) in enumerate(model.mem):
        endpoints = model.xy[[a, b]]
        color = colors[i] if colors is not None else COL[group]
        ax.plot(*endpoints.T, color=color, lw=2.2, zorder=1)
        if ids:
            xx, yy = endpoints.mean(axis=0)
            offsets = [(0, -0.14), (0, 0.22), (0.2, 0), (0, 0.23)]
            ox, oy = offsets[group]
            ax.text(
                xx + ox,
                yy + oy,
                f'M{i + 1:02}',
                ha='left' if group == 2 else 'center',
                va='center',
                fontsize=8,
                zorder=4)
    ax.scatter(*model.xy.T, s=13, c='#20242b', zorder=3)
    if labels:
        for (x, y), name in zip(model.xy, model.names):
            ax.text(x + 0.06, y + (0.2 if y else 0.16), name, fontsize=8, ha='left', va='center')
    if support:
        draw_supports(ax, model)
    ax.set_xlim(-0.8, 12.8)
    ax.set_ylim(-0.65, model.h + 0.65)
    set_drawing_axes(ax)


def draw_plan(ax, model, title, top=True):
    for y in [0, W]:
        ax.plot([0, 12], [y, y], color=COL[1 if top else 0], lw=2)
    for x in np.arange(model.n + 1) * model.dx:
        ax.plot([x, x], [0, W], color=COL[4 if top else 5], lw=2)
    for station in range(model.n):
        x = station * model.dx
        ax.plot([x, x + model.dx], [0, W], color=COL[6], lw=1.25)
        ax.plot([x, x + model.dx], [W, 0], color=COL[6], lw=1.25)
    draw_dimension(ax, 0, -0.38, 12, -0.38, '12.000 m')
    ax.annotate('', (12.45, W), (12.45, 0), arrowprops=dict(arrowstyle='<->', lw=0.8))
    ax.text(12.63, W / 2, '2.000 m', rotation=90, va='center', fontsize=9)
    ax.set_title(title, loc='left', fontweight='bold')
    ax.set_xlim(-0.5, 13.1)
    ax.set_ylim(-0.65, W + 0.3)
    set_drawing_axes(ax)


def draw_side_elevation(model, result, image_dir):
    sections = result['sec']
    panel_count = model.n
    height = model.h
    panel_length = model.dx
    fig, ax = plt.subplots(figsize=(12, 4.9))
    draw_truss(ax, model, labels=True, ids=True)
    ax.set_ylim(-0.95, height + 1.45)
    ax.set_xlim(-0.95, 13.15)
    ax.plot(
        [0, 12],
        [height + 0.07, height + 0.07],
        color='#a78150',
        lw=4,
        solid_capstyle='butt',
        zorder=0)
    draw_dimension(ax, 0, height + 0.98, 12, height + 0.98, '12.000 m span')
    for station in range(panel_count):
        draw_dimension(
            ax,
            station * panel_length,
            height + 0.59,
            (station + 1) * panel_length,
            height + 0.59,
            f'{panel_length:.3f} m',
            0.025)
    ax.annotate('', (-0.45, height), (-0.45, 0), arrowprops=dict(arrowstyle='<->', lw=0.8))
    ax.text(-0.65, height / 2, f'{height:.3f} m', rotation=90, va='center')
    ax.text(0, -0.56, 'A — pin', ha='center')
    ax.text(12, -0.56, 'B — roller', ha='center')
    handles = []
    for group in range(4):
        member_length = model.L[model.g == group][0]
        label = (f'{GROUPS[group].title()}: {secstr(sections[group])} in'
                 f' | L = {member_length:.3f} m')
        handles.append(Line2D([0], [0], color=COL[group], lw=3, label=label))
    deck_label = (f"Timber deck: {result['deck'] * 1000:.0f} mm thick; "
                  "nominal width 2.000 m")
    handles.append(Line2D([0], [0], color='#a78150', lw=4, label=deck_label))
    ax.legend(
        handles=handles,
        loc='upper center',
        bbox_to_anchor=(0.5, -0.01),
        ncol=2,
        frameon=False,
        fontsize=9)
    ax.set_title(
        'FINAL DESIGN | Longitudinal side elevation — one of two identical trusses',
        loc='left',
        fontweight='bold',
        pad=12)
    save_figure(fig, 'final-elevation', image_dir)


def draw_initial_sketches(image_dir):
    fig, axs = plt.subplots(3, 1, figsize=(10, 6.4))
    for ax, kind in zip(axs, ['Pratt', 'Howe', 'X']):
        alternative = Model(4, 2, kind)
        draw_truss(ax, alternative, colors=['#536575' if group != 3 else '#236aa3' for group in alternative.g])
        ax.set_title(
            f"{('X-braced' if kind == 'X' else kind)} — {len(alternative.mem)} members per side; four-panel illustration",
            loc='left',
            fontsize=10,
            fontweight='bold')
    fig.tight_layout()
    save_figure(fig, 'initial-sketches', image_dir)


def draw_global_fbd(model, result, image_dir):
    panel_count = model.n
    panel_length = model.dx
    pedestrian = result['live'] / 1000
    dead_loads = result['dead'] / 1000
    _, reaction_a, reaction_b = result['reac'] / 1000
    total_dead = result['total'] * G / 1000
    fig, ax = plt.subplots(figsize=(12, 4))
    ax.plot([0, 12], [0, 0], color='#546170', lw=4)
    set_drawing_axes(ax)
    ax.set_xlim(-0.95, 12.95)
    ax.set_ylim(-1.55, 2.05)
    for station in range(panel_count + 1):
        x = station * panel_length
        pedestrian_at_station = 2 * (pedestrian[station] + pedestrian[panel_count + 1 + station])
        dead_at_station = 2 * (dead_loads[station] + dead_loads[panel_count + 1 + station])
        draw_arrow(ax, x, 1.05, 0, -1.01, '#b54440')
        ax.text(
            x,
            1.14,
            f'P {pedestrian_at_station:.3f} + D {dead_at_station:.3f}\n= {pedestrian_at_station + dead_at_station:.3f}',
            ha='center',
            va='bottom',
            fontsize=10,
            color='#873c32')
    for x, reaction in [(0, 2 * reaction_a), (12, 2 * reaction_b)]:
        draw_arrow(ax, x, -0.85, 0, 0.8, '#22734c')
        ax.text(x, -1.02, f'{reaction:.3f} kN', ha='center', color='#22734c')
    ax.text(
        6,
        -0.72,
        f'Pedestrian = 30.000 kN  |  Dead = {total_dead:.3f} kN  |  Total = {30 + total_dead:.3f} kN',
        ha='center',
        fontsize=10)
    ax.text(
        6,
        -1.23,
        'Each upward reaction is the sum of two support reactions. All force labels in kN.',
        ha='center',
        fontsize=9)
    ax.set_title('WHOLE BRIDGE FBD | Combined pedestrian + self-weight', loc='left', fontweight='bold')
    save_figure(fig, 'global-fbd', image_dir)


def draw_planar_fbd(model, result, image_dir):
    panel_count = model.n
    panel_length = model.dx
    height = model.h
    forces = result['N']
    pedestrian = result['live'] / 1000
    dead_loads = result['dead'] / 1000
    _, reaction_a, reaction_b = result['reac'] / 1000
    fig, ax = plt.subplots(figsize=(12, 5.5))
    draw_truss(ax, model, ['#236aa3' if group == 3 else '#b8bfc6' for group in model.g], support=False)
    ax.set_xlim(-1.05, 13.05)
    ax.set_ylim(-2.05, height + 1.65)
    for i, (a, b, group) in enumerate(model.mem):
        if group != 3:
            continue
        x, y = model.xy[[a, b]].mean(axis=0)
        vector = model.xy[b] - model.xy[a]
        angle = np.degrees(np.arctan2(vector[1], vector[0]))
        angle = (angle + 90) % 180 - 90
        ax.text(
            x,
            y + 0.2,
            f"M{i + 1:02}: {abs(forces[i] / 1000):.3f} {('T' if forces[i] >= 0 else 'C')}",
            rotation=angle,
            rotation_mode='anchor',
            ha='center',
            va='bottom',
            color='#236aa3',
            fontsize=9,
            fontweight='bold')
    for station in range(panel_count + 1):
        x = station * panel_length
        top_joint = panel_count + 1 + station
        draw_arrow(ax, x, height + 0.82, 0, -0.78, '#b54440')
        ax.text(
            x,
            height + 0.91,
            f'P {pedestrian[top_joint]:.3f} + D {dead_loads[top_joint]:.3f}\n= {pedestrian[top_joint] + dead_loads[top_joint]:.3f}',
            ha='center',
            va='bottom',
            fontsize=9,
            color='#873c32')
        ax.text(x + 0.1, height + 0.12, model.names[top_joint], fontsize=8)
        draw_arrow(ax, x, 0.57, 0, -0.54, '#b77922')
        ax.text(x + 0.12, 0.58, f'D {dead_loads[station]:.3f}', color='#986310', fontsize=9, ha='left')
        ax.text(x + 0.1, -0.15, model.names[station], fontsize=8)
    for x, reaction in [(0, reaction_a), (12, reaction_b)]:
        draw_arrow(ax, x, -0.92, 0, 0.88, '#22734c')
        ax.text(
            x,
            -1.08,
            f"{('Ay' if x == 0 else 'By')} = {reaction:.3f}",
            ha='center',
            color='#22734c',
            fontsize=10)
    ax.text(-0.1, -1.39, 'Ax = 0', ha='center', fontsize=9)
    ax.text(
        6,
        -1.42,
        f'One side: P = {pedestrian.sum():.3f}, D = {dead_loads.sum():.3f}, P + D = {pedestrian.sum() + dead_loads.sum():.3f} kN',
        ha='center',
        fontsize=10)
    ax.text(
        6,
        -1.75,
        'Blue diagonal labels = internal axial forces (T: tension; C: compression), not external loads.',
        ha='center',
        fontsize=9,
        color='#236aa3')
    ax.set_title(
        'PLANAR FBD + DIAGONAL MEMBER FORCES | Combined service load (kN)',
        loc='left',
        fontweight='bold')
    save_figure(fig, 'planar-fbd', image_dir)


def draw_joint_fbd(model, result, image_dir):
    panel_count = model.n
    forces = result['N']
    pedestrian = result['live'] / 1000
    dead_loads = result['dead'] / 1000
    _, reaction_a, _ = result['reac'] / 1000
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.0))
    for ax, joint in zip(axs, [0, panel_count + 1]):
        ax.scatter([0], [0], s=32, c='black', zorder=5)
        set_drawing_axes(ax)
        ax.set_xlim(-1.7, 1.9)
        ax.set_ylim(-1.7, 1.7)
        for i, (a, b, group) in enumerate(model.mem):
            if joint not in (a, b):
                continue
            direction = (model.xy[b if a == joint else a] - model.xy[joint]) / model.L[i]
            force = forces[i] / 1000
            if abs(force) < 1e-08:
                ax.plot([0, direction[0]], [0, direction[1]], ls='--', color='#999')
                ax.text(direction[0], direction[1] + 0.13, f'M{i + 1:02} = 0', ha='center')
                continue
            arrow_end = direction * np.sign(force) * 0.82
            color = '#236aa3' if force > 0 else '#b54440'
            draw_arrow(ax, 0, 0, *arrow_end, color)
            ax.text(
                arrow_end[0] * 1.24 - 0.07,
                arrow_end[1] * 1.24,
                f"M{i + 1:02}\n{abs(force):.3f} {('T' if force > 0 else 'C')}",
                ha='right' if abs(arrow_end[0]) < 0.1 else 'center',
                va='center',
                color=color,
                fontsize=9)
        external_force = (reaction_a if joint == 0 else 0) - pedestrian[joint] - dead_loads[joint]
        arrow_y = np.sign(external_force) * 1.42
        draw_arrow(ax, 0, 0, 0, arrow_y, '#22734c')
        ax.text(
            0.1,
            arrow_y,
            f'Net external\n{abs(external_force):.3f} kN',
            ha='left',
            va='center',
            fontsize=9,
            color='#22734c')
        ax.set_title(f'Joint {model.names[joint]} — forces in kN', loc='left', fontweight='bold')
    fig.tight_layout()
    save_figure(fig, 'joint-fbd', image_dir)


def draw_member_forces(model, result, image_dir):
    forces = result['N']
    fig, ax = plt.subplots(figsize=(12, 4))
    colors = ['#236aa3' if force > 1e-08 else '#b54440' if force < -1e-08 else '#858585' for force in forces]
    draw_truss(ax, model, colors, labels=True)
    for i, (a, b, group) in enumerate(model.mem):
        x, y = model.xy[[a, b]].mean(axis=0)
        offsets = [(0, -0.16), (0, 0.13), (0.17, 0), (0, 0.23)]
        ox, oy = offsets[group]
        ax.text(
            x + ox,
            y + oy,
            f'{forces[i] / 1000:+.2f}',
            ha='left' if group == 2 else 'center',
            va='center',
            fontsize=9,
            color=colors[i])
    ax.set_title(
        'Member forces (kN) | blue: tension (+), red: compression (−), grey: zero',
        loc='left',
        fontweight='bold')
    save_figure(fig, 'member-forces', image_dir)


def draw_deflection(model, result, image_dir):
    panel_count = model.n
    deflections = result['delta']
    fig, ax = plt.subplots(figsize=(8.5, 4))
    x = model.xy[:panel_count + 1, 0]
    ax.plot(x, deflections[:panel_count + 1] * 1000, 'o-', label='Bottom nodes')
    ax.plot(x, deflections[panel_count + 1:] * 1000, 's--', label='Top nodes')
    ax.set(
        xlabel='Distance along span (m)',
        ylabel='Downward displacement (mm)',
        title='Calculated longitudinal truss deflection')
    ax.grid(alpha=0.2)
    ax.legend()
    fig.tight_layout()
    save_figure(fig, 'deflection', image_dir)


def draw_design_iterations(cases, image_dir):
    fig, ax = plt.subplots(figsize=(10, 4.4))
    candidates = sorted([case for case in cases if case[0] != 'Baseline'],
                        key=lambda case: case[2]['total'])
    best_by_topology = []
    for kind in ['Pratt', 'Howe', 'X']:
        matching_cases = [case for case in candidates if case[1].kind == kind]
        best = min(matching_cases, key=lambda case: case[2]['total'])
        best_by_topology.append(best)
    masses = [case[2]['total'] for case in best_by_topology]
    labels = [f'{case[1].kind} | {case[1].n} panels | {case[1].h:g} m' for case in best_by_topology]
    ax.barh(labels, masses, color=['#236aa3', '#aab3bc', '#aab3bc'])
    ax.invert_yaxis()
    ax.set_xlim(0, max(masses) * 1.19)
    ax.set_xlabel('Modeled bridge mass (kg)')
    ax.set_title('Lightest feasible candidate by topology', loc='left', fontweight='bold')
    ax.grid(axis='x', alpha=0.2)
    for i, mass in enumerate(masses):
        ax.text(mass + 18, i, f'{mass:,.1f} kg', va='center')
        fig.tight_layout()
    save_figure(fig, 'design-iterations', image_dir)


def draw_plan_bracing(model, image_dir):
    fig, ax = plt.subplots(figsize=(11, 3.7))
    draw_plan(ax, model, 'SUPPLEMENT | Plan bracing layout — deck removed', True)
    ax.text(
        6,
        -0.63,
        'Same X pattern at bottom level; floor beams above, ties below.',
        ha='center',
        fontsize=9)
    ax.set_ylim(-0.85, W + 0.3)
    save_figure(fig, 'plan-layout', image_dir)


def draw_hss_sections(result, image_dir):
    sections = result['sec']
    unique_sections = list(dict.fromkeys(sections))
    fig, axs = plt.subplots(1, len(unique_sections), figsize=(3.2 * len(unique_sections), 3.5))
    for ax, section in zip(np.atleast_1d(axs), unique_sections):
        width, depth, wall = np.array(section) * 25.4
        ax.add_patch(Rectangle((0, 0), width, depth, fc='#a5afb8', ec='#334155'))
        ax.add_patch(Rectangle((wall, wall),
            width - 2 * wall,
            depth - 2 * wall,
            fc='white',
            ec='#334155'))
        set_drawing_axes(ax)
        ax.set_xlim(-23, width + 25)
        ax.set_ylim(-24, depth + 26)
        draw_dimension(ax, 0, depth + 10, width, depth + 10, f'{width:.2f} mm', 1)
        ax.annotate('', (width + 9, depth), (width + 9, 0), arrowprops=dict(arrowstyle='<->', lw=0.8))
        ax.text(width + 13, depth / 2, f'{depth:.2f} mm', rotation=90, va='center')
        ax.annotate(
            f't = {wall:.3f} mm',
            (wall / 2, depth * 0.5),
            (-17, -12),
            arrowprops=dict(arrowstyle='->', lw=0.8),
            fontsize=9)
        ax.set_title(secstr(section) + ' in', fontsize=10, fontweight='bold')
    fig.suptitle('Standard HSS nominal dimensions — schematic sharp corners', fontweight='bold')
    fig.tight_layout()
    save_figure(fig, 'section-details', image_dir)


def write_csv(directory, filename, headers, rows):
    with (directory / filename).open('w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(rows)


def export_member_table(model, result, data_dir):
    sections = result['sec']
    forces = result['N']
    midspan = model.n + 1 + model.n // 2
    rows = []
    for i, (start, end, group) in enumerate(model.mem):
        length = model.L[i]
        section = sections[group]
        area = result['A'][i]
        inertia = min(result['Ix'][i], result['Iy'][i])
        virtual_force = result['virtual'][midspan, i]
        virtual_work_mm = forces[i] * virtual_force * length / (E * area) * 1000
        rows.append([
            f'M{i+1:02}', model.names[start], model.names[end], GROUPS[group],
            length, secstr(section), *(np.array(section) * 25.4),
            unitmass(section), area * 1e6, inertia * 1e12,
            forces[i] / 1000, result['stress'][i] / 1e6,
            result['cap'][i] / 1000, result['fs'][i], result['mass'][i],
            virtual_force, virtual_work_mm,
        ])
    headers = [
        'ID', 'joint1', 'joint2', 'group', 'length_m', 'HSS_designation',
        'width_mm', 'depth_mm', 'nominal_wall_mm', 'kg_per_m',
        'A_design_mm2', 'I_min_mm4', 'force_kN', 'stress_MPa',
        'nominal_capacity_kN', 'FS', 'mass_kg',
        'virtual_force_ratio_top_midspan', 'virtual_work_mm',
    ]
    write_csv(data_dir, 'members.csv', headers, rows)


def export_node_table(model, result, data_dir):
    pedestrian = result['live'] / 1000
    dead = result['dead'] / 1000
    displacement = result['delta'] * 1000
    rows = []
    for i, (name, position) in enumerate(zip(model.names, model.xy)):
        rows.append([name, *position, pedestrian[i], dead[i],
                     pedestrian[i] + dead[i], displacement[i]])
    headers = ['joint', 'x_m', 'z_m', 'pedestrian_kN', 'dead_kN',
               'combined_down_kN', 'deflection_down_mm']
    write_csv(data_dir, 'nodes.csv', headers, rows)


def export_auxiliary_table(model, result, data_dir):
    sections = result['sec']
    rows = []
    for i, (start, end, group) in enumerate(model.aux):
        start_name = ('L' if start[0] == 0 else 'R') + model.names[start[1]]
        end_name = ('L' if end[0] == 0 else 'R') + model.names[end[1]]
        section = sections[group]
        scope = ('beam bending/shear checked' if group == 4
                 else 'mass only; lateral force not evaluated')
        rows.append([f'A{i+1:02}', start_name, end_name, GROUPS[group],
                     model.auxL[i], secstr(section), unitmass(section),
                     result['auxmass'][i], scope])
    headers = ['ID', 'joint1', 'joint2', 'group', 'length_m',
               'HSS_designation', 'kg_per_m', 'mass_kg', 'scope']
    write_csv(data_dir, 'auxiliary-members.csv', headers, rows)


def export_floor_beam_table(model, result, data_dir):
    rows = []
    for station in range(model.n + 1):
        rows.append([
            station, result['beamw'][station] / 1000,
            result['beamM'][station] / 1000, result['beamV'][station] / 1000,
            result['bs'][station] / 1e6, result['bv'][station] / 1e6,
            result['bd'][station] * 1000, result['bfs'][station],
        ])
    headers = ['station', 'w_kN_m', 'M_kNm', 'V_kN', 'bending_MPa',
               'shear_MPa', 'deflection_mm', 'FS']
    write_csv(data_dir, 'floor-beams.csv', headers, rows)


def export_iteration_table(cases, data_dir):
    rows = []
    for label, model, result in cases:
        section_list = '; '.join(secstr(s) for s in result['sec'])
        rows.append([label, model.kind, model.n, model.h,
                     result['deck'] * 1000, result['total'], result['minfs'],
                     result['bound'] * 1000, section_list])
    headers = ['case', 'topology', 'panels', 'height_m', 'deck_mm',
               'mass_kg', 'minimum_checked_FS', 'deflection_bound_mm',
               'sections_in_group_order']
    write_csv(data_dir, 'iterations.csv', headers, rows)


def export_section_catalog(data_dir):
    rows = []
    for section, properties in DATA.items():
        rows.append([secstr(section), *section, *properties, unitmass(section)])
    headers = ['designation', 'width_in', 'depth_in', 'nominal_wall_in',
               'nominal_lb_ft', 'design_A_in2', 'design_Ix_in4',
               'design_Iy_in4', 'nominal_kg_m']
    write_csv(data_dir, 'hss-catalog.csv', headers, rows)


def export_mass_table(model, result, data_dir):
    sections = result['sec']
    rows = []
    group_masses = []
    for group, name in enumerate(GROUPS):
        if group < 4:
            # Primary member data are for one truss; the bridge has two.
            mask = model.g == group
            lengths = model.L[mask]
            masses = result['mass'][mask]
            count = 2 * len(lengths)
            mass = masses.sum() * 2
        else:
            mask = model.auxG == group
            lengths = model.auxL[mask]
            masses = result['auxmass'][mask]
            count = len(lengths)
            mass = masses.sum()
        group_masses.append(mass)
        section = sections[group]
        width, depth, wall = np.array(section) * 25.4
        area, ix, iy = prop(section)
        rows.append([
            name, secstr(section), f'{width:.2f} × {depth:.2f} × {wall:.3f}',
            count, f'{lengths[0]:.3f}', f'{unitmass(section):.4f}',
            f'{mass:.2f}', f'{area*1e6:.1f}', f'{min(ix, iy)*1e12:.0f}',
        ])
    assert abs(sum(group_masses) + result['dm'] - result['total']) < 1e-8
    headers = ['group', 'HSS', 'width_depth_wall_mm', 'count_whole_bridge',
               'length_each_m', 'nominal_kg_m', 'total_kg', 'A_design_mm2',
               'I_min_mm4']
    write_csv(data_dir, 'bill-of-materials.csv', headers, rows)


def write_summary(label, model, result, directory):
    """Write a numerical summary rather than replace the edited portfolio."""
    truss_deflection = np.max(np.abs(result['delta'])) * 1000
    deck_deflection = result['du'] * 1000
    beam_deflection = np.max(result['bd']) * 1000
    text = f"""# Truss bridge calculation summary

Selected design: {label}

| Quantity | Result |
|---|---:|
| Span | 12 m |
| Truss height | {model.h:g} m |
| Panel count | {model.n} |
| Total modeled mass | {result['total']:.3f} kg |
| Minimum checked safety factor | {result['minfs']:.6f} |
| Maximum planar truss deflection | {truss_deflection:.6f} mm |
| Maximum floor-beam deflection | {beam_deflection:.6f} mm |
| Maximum timber deck deflection | {deck_deflection:.6f} mm |
| Combined deflection estimate | {result['bound']*1000:.6f} mm |

The results apply to the modeled symmetric gravity-load case. Auxiliary
bracing is included in mass but its lateral resistance is not verified.

The CSV tables and calculation plots are in `files/` and `images/`.
This is a calculation summary, not the final portfolio page.
"""
    (directory / 'summary.md').write_text(text, encoding='utf-8')


def export(cases, label, model, result):
    image_dir = PREVIEW_ROOT / 'images'
    data_dir = PREVIEW_ROOT / 'files'
    image_dir.mkdir(parents=True, exist_ok=True)
    data_dir.mkdir(parents=True, exist_ok=True)

    draw_side_elevation(model, result, image_dir)
    draw_initial_sketches(image_dir)
    draw_global_fbd(model, result, image_dir)
    draw_planar_fbd(model, result, image_dir)
    draw_joint_fbd(model, result, image_dir)
    draw_member_forces(model, result, image_dir)
    draw_deflection(model, result, image_dir)
    draw_design_iterations(cases, image_dir)
    draw_plan_bracing(model, image_dir)
    draw_hss_sections(result, image_dir)

    export_member_table(model, result, data_dir)
    export_node_table(model, result, data_dir)
    export_auxiliary_table(model, result, data_dir)
    export_floor_beam_table(model, result, data_dir)
    export_iteration_table(cases, data_dir)
    export_section_catalog(data_dir)
    export_mass_table(model, result, data_dir)
    write_summary(label, model, result, PREVIEW_ROOT)
    print(f'Calculation plots and tables saved to {PREVIEW_ROOT}')


if __name__ == '__main__':
    from analysis import compare_designs

    cases, (label, model, result) = compare_designs()
    export(cases, label, model, result)
