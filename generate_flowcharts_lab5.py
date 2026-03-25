import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

OUTDIR = os.path.dirname(os.path.abspath(__file__))

FONT = "DejaVu Sans"
LW = 1.8; ALW = 1.6
C_S="#1A237E";F_S="#E8EAF6"
C_P="#1565C0";F_P="#E3F2FD"
C_D="#4A148C";F_D="#EDE7F6"
C_AR="#263238"; C_LB="#546E7A"

def add_text(ax, x, y, text, color, fs=11, bold=False):
    ax.text(x, y, text, ha="center", va="center", fontsize=fs,
            fontfamily=FONT, color=color, multialignment="center",
            fontweight='bold' if bold else 'normal', zorder=5)

def draw_oval(ax, x, y, w, h, t):
    ax.add_patch(mpatches.FancyBboxPatch((x-w/2, y-h/2), w, h,
        boxstyle="round,pad=0.28", lw=LW, edgecolor=C_S, facecolor=F_S, zorder=3))
    add_text(ax, x, y, t, C_S, 10, bold=True)

def draw_rect(ax, x, y, w, h, t):
    ax.add_patch(mpatches.FancyBboxPatch((x-w/2, y-h/2), w, h,
        boxstyle="square,pad=0", lw=LW, edgecolor=C_P, facecolor=F_P, zorder=3))
    add_text(ax, x, y, t, C_P, 11)

def draw_diam(ax, x, y, w, h, t):
    xs = [x, x+w/2, x, x-w/2]
    ys = [y+h/2, y, y-h/2, y]
    ax.add_patch(mpatches.Polygon(list(zip(xs,ys)), closed=True,
        lw=LW, edgecolor=C_D, facecolor=F_D, zorder=3))
    add_text(ax, x, y, t, C_D, 11)

def path(ax, pts, arr=True):
    if len(pts) < 2: return
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    
    # Використовуємо 'projecting' та 'miter' щоб уникнути дірок на кутах розгалужень
    ax.plot(xs, ys, color=C_AR, lw=ALW, zorder=2, solid_joinstyle='miter', solid_capstyle='projecting')
    
    if arr:
        ax.annotate("", xy=pts[-1], xytext=pts[-2],
            arrowprops=dict(arrowstyle="-|>", facecolor=C_AR, edgecolor=C_AR, lw=ALW, mutation_scale=16), zorder=4)

def lbl(ax, x, y, t):
    ax.text(x, y, t, fontsize=9, color=C_LB, fontfamily=FONT,
            ha="center", va="center", zorder=6)

def new_fig(w, h):
    fig,ax=plt.subplots(figsize=(w, h))
    ax.set_xlim(0, w); ax.set_ylim(0, h); ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")
    # Видалив завислий текст-заголовок, щоб він не дублювався і не перекривав лінії (помилка з 2 фото)
    return fig,ax

def save_svg(fig, name):
    path_file = os.path.join(OUTDIR, name)
    plt.tight_layout()
    fig.savefig(path_file, format="svg", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  SVG: {name}")

def svg_stack_max():
    W_C=16; H_C=30
    fig, ax = new_fig(W_C, H_C)
    
    CX = 8.0; X_L1 = 2.0; X_R_IF = 12.5; X_R_L1 = 14.5; X_L2 = 2.0
    W_R = 6.0; H_R = 1.2
    W_D = 7.0; H_D = 1.6
    W_O = 6.0; H_O = 1.0

    y_start = 28.5
    y_init = 26.0
    y_loop1 = 23.0
    y_pop = 20.0
    y_if = 17.0
    y_set = 14.0
    y_push = 11.0

    y_loop2 = 6.5
    y_restore = 3.5
    y_end = 1.0

    draw_oval(ax, CX, y_start, W_O+2.0, H_O, "Початок\\nget_max()")
    draw_rect(ax, CX, y_init, W_R+1.0, 1.2, "temp_stack = Stack()\\nmax_val = -inf")
    draw_diam(ax, CX, y_loop1, W_D, H_D, "not is_empty()?")
    draw_rect(ax, CX, y_pop, W_R, H_R, "val = pop()")
    draw_diam(ax, CX, y_if, W_D, H_D, "val > max_val?")
    draw_rect(ax, CX, y_set, W_R, H_R, "max_val = val")
    draw_rect(ax, CX, y_push, W_R, H_R, "temp_stack.push(val)")
    
    draw_diam(ax, CX, y_loop2, W_D+1.0, H_D, "not temp_stack.is_empty()?")
    draw_rect(ax, CX, y_restore, W_R, H_R, "self.push(\\ntemp_stack.pop())")
    draw_oval(ax, CX, y_end, W_O, H_O, "Повернення\\nmax_val")

    path(ax, [(CX, y_start-H_O/2), (CX, y_init+1.2/2)])
    path(ax, [(CX, y_init-1.2/2), (CX, y_loop1+H_D/2)])

    # Loop 1
    path(ax, [(CX, y_loop1-H_D/2), (CX, y_pop+H_R/2)]); lbl(ax, CX+0.4, y_loop1-H_D/2-0.3, "ТАК")
    path(ax, [(CX+W_D/2, y_loop1), (X_R_L1, y_loop1), (X_R_L1, y_loop2+1.5), (CX, y_loop2+1.5)])
    lbl(ax, CX+W_D/2+0.3, y_loop1+0.3, "НІ")
    path(ax, [(CX, y_loop2+1.5), (CX, y_loop2+H_D/2)])

    path(ax, [(CX, y_pop-H_R/2), (CX, y_if+H_D/2)])
    
    # If condition branches
    path(ax, [(CX, y_if-H_D/2), (CX, y_set+H_R/2)]); lbl(ax, CX+0.4, y_if-H_D/2-0.3, "ТАК")
    
    Y_MERGE = y_push+H_R/2+0.6
    
    # Створюємо чисту вертикальну лінію що йде від СЕТ (аварійно заблокує всі 'дірки', якщо такі є)
    path(ax, [(CX, y_set-H_R/2), (CX, y_push+H_R/2)], arr=True)
    
    # НІ Гілка у if - МАЄ ТЕПЕР СТРІЛКУ! (щоб не було зламаного кута як на 1 фото)
    path(ax, [(CX+W_D/2, y_if), (X_R_IF, y_if), (X_R_IF, Y_MERGE), (CX, Y_MERGE)], arr=True)
    lbl(ax, CX+W_D/2+0.3, y_if+0.3, "НІ")
    
    # Back Loop 1 (знову із виправленими кутами і стрілкою)
    Y_BACK1 = y_push-H_R/2-0.8
    path(ax, [(CX, y_push-H_R/2), (CX, Y_BACK1), (X_L1, Y_BACK1), (X_L1, y_loop1+1.5), (CX, y_loop1+1.5)], arr=True)

    # Loop 2
    path(ax, [(CX, y_loop2-H_D/2), (CX, y_restore+H_R/2)]); lbl(ax, CX+0.4, y_loop2-H_D/2-0.3, "ТАК")
    path(ax, [(CX+W_D/2+0.5, y_loop2), (X_R_IF, y_loop2), (X_R_IF, y_end+1.5), (CX, y_end+1.5), (CX, y_end+H_O/2)])
    lbl(ax, CX+W_D/2+0.8, y_loop2+0.3, "НІ")
    
    # Back Loop 2
    Y_BACK2 = y_restore-H_R/2-0.8
    path(ax, [(CX, y_restore-H_R/2), (CX, Y_BACK2), (X_L2, Y_BACK2), (X_L2, y_loop2+1.5), (CX, y_loop2+1.5)], arr=True)

    save_svg(fig, "fc_stack_max.svg")


def svg_queue_ram():
    W_C=16; H_C=28
    fig, ax = new_fig(W_C, H_C)
    
    CX = 8.0; X_L = 2.0; X_R = 14.0
    W_R=6.5; H_R=1.2; W_D=6.0; H_D=1.4; W_O=6.0; H_O=1.0

    y_start = 26.0
    y_init  = 23.0
    y_loop  = 19.5
    y_deq   = 16.0
    y_add   = 13.0
    y_enq   = 10.0
    y_inc   = 7.0 
    y_end   = 3.0 

    draw_oval(ax, CX, y_start, W_O+3.6, H_O, "Початок\\ncalculate_total_ram()")
    draw_rect(ax, CX, y_init, W_R*1.2, 1.6, "total_ram = 0\\nsize = self.count\\ni = 0")
    draw_diam(ax, CX, y_loop, W_D, H_D, "i < size?")
    draw_rect(ax, CX, y_deq, W_R+1.4, H_R, "pc_name, ram = dequeue()")
    draw_rect(ax, CX, y_add, W_R, H_R, "total_ram += ram")
    draw_rect(ax, CX, y_enq, W_R+0.8, H_R, "enqueue(pc_name, ram)")
    draw_rect(ax, CX, y_inc, W_R, H_R, "i += 1")
    draw_oval(ax, CX, y_end, W_O, H_O, "Повернення\\ntotal_ram")

    path(ax, [(CX, y_start-H_O/2), (CX, y_init+1.6/2)])
    path(ax, [(CX, y_init-1.6/2), (CX, y_loop+H_D/2)])
    
    path(ax, [(CX, y_loop-H_D/2), (CX, y_deq+H_R/2)]); lbl(ax, CX+0.4, y_loop-H_D/2-0.3, "ТАК")
    path(ax, [(CX+W_D/2, y_loop), (X_R, y_loop), (X_R, y_end+H_O/2+1.0), (CX, y_end+H_O/2+1.0), (CX, y_end+H_O/2)])
    lbl(ax, CX+W_D/2+0.3, y_loop+0.3, "НІ")
    
    path(ax, [(CX, y_deq-H_R/2), (CX, y_add+H_R/2)])
    path(ax, [(CX, y_add-H_R/2), (CX, y_enq+H_R/2)])
    path(ax, [(CX, y_enq-H_R/2), (CX, y_inc+H_R/2)])
    
    path(ax, [(CX, y_inc-H_R/2), (CX, y_inc-H_R/2-1.0), (X_L, y_inc-H_R/2-1.0), (X_L, y_loop+1.5), (CX, y_loop+1.5)], arr=True)
    
    save_svg(fig, "fc_queue_ram.svg")

if __name__ == '__main__':
    print("Генеруємо Виправлені SVG для Лабораторної №5...")
    svg_stack_max()
    svg_queue_ram()
    print("Готово!")
