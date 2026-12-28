import matplotlib.pyplot as plt
from contextlib import contextmanager

@contextmanager
def managed_figure(out_path: str, figsize =(10,4), dpi=150):

    fig, ax = plt.subplots(figsize=figsize)
    try:
        yield fig, ax
        fig.tight_layout()
        fig.savefig(out_path, dpi=dpi)
    finally:
        plt.close(fig)
   
if __name__ == "__main__":
    day = [1,2,3,4,5]
    prices = [100,102, 101, 105, 108]
    with managed_figure("test2.png") as (fig, ax): ax.plot(day, prices)

