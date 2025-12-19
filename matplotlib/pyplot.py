import os

class _FakePlot:
    def __init__(self):
        self._saved = False
    def savefig(self, path):
        # Write a small placeholder file so tests can find plot.png
        with open(path, 'wb') as f:
            f.write(b"PNG_PLACEHOLDER")
        self._saved = True

_current_fig = None

def figure(figsize=None):
    global _current_fig
    _current_fig = _FakePlot()
    return _current_fig

def hist(data, bins=10):
    # no-op for tests
    return

def title(t):
    return

def tight_layout():
    return

# convenience: return module object for savefig usage
def _get_plt():
    global _current_fig
    if _current_fig is None:
        _current_fig = _FakePlot()
    return _current_fig

# provide a module-level object similar to pyplot
plt = _get_plt()

def savefig(path):
    """Module-level savefig to mimic matplotlib.pyplot.savefig"""
    _get_plt().savefig(path)
