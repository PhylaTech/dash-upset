# dash-upset

Interactive [UpSet plots](https://upset.app) for [Plotly Dash](https://dash.plotly.com).

**[Documentation and live explorer](https://dash-upset.phylatech.com)**

## What is an UpSet plot?

An UpSet plot visualizes the intersections of many sets. Venn and Euler
diagrams become unreadable past three or four sets; UpSet replaces the
overlapping circles with:

- a **matrix** whose columns are sets and whose rows are intersections (filled,
  connected dots show which sets participate in each intersection),
- **set-size bars** giving the cardinality of each individual set, and
- **intersection-size bars** giving the size of each intersection.

This scales to dozens of sets and makes the large intersections obvious at a
glance. `dash-upset` brings it to Dash as a reusable, themeable,
callback-friendly component.

## Why dash-upset

- **Pure Python, MIT-licensed.** All UpSet logic (counting modes, sorting,
  filtering, deviation, theming) composes a Plotly figure in Python. No heavy
  JavaScript stack, and it renders in notebooks.
- **Drop-in Dash component.** `UpSet` renders that figure and turns clicks into
  ordinary component properties, so callbacks use the standard
  `Input(id, property)`. The compiled React layer ships prebuilt, so installing
  needs no Node toolchain.
- **One input, two ways to render.** The same data drives a live `UpSet`
  component or a static `create_upset` figure for notebooks and publication
  export (PNG / SVG / PDF).

## Installation

```bash
pip install dash-upset
```

Requires Python 3.10 or newer. Runtime dependencies are `dash`, `plotly`, and
`narwhals`.

> **conda-forge:** The recipe is submitted
> ([conda-forge/staged-recipes#34277](https://github.com/conda-forge/staged-recipes/pull/34277))
> and awaiting review. Once the feedstock is live,
> `conda install -c conda-forge dash-upset` will work. Until then, install
> from PyPI with pip (or `pixi add --pypi dash-upset` in a pixi project).

## Quick start

Drop the `UpSet` component into a Dash layout with a dataframe of boolean
indicator columns (one per set). Clicks surface as component properties your
callbacks read the standard Dash way:

```python
import pandas as pd
from dash import Dash, Input, Output, callback, html
from dash_upset import UpSet

# One row per misclassified test example; 1 = that model got it wrong.
# Overlaps are the shared hard cases; singletons are each model's blind spots.
df = pd.DataFrame(
    {
        "ResNet": [1, 1, 0, 1, 0, 1],
        "ViT": [1, 1, 1, 0, 0, 1],
        "XGBoost": [0, 1, 1, 1, 1, 0],
    }
)

app = Dash(__name__)
app.layout = html.Div(
    [
        UpSet(id="errors", data=df, sets=["ResNet", "ViT", "XGBoost"]),
        html.Pre(id="out"),
    ]
)


@callback(Output("out", "children"), Input("errors", "selected_intersection"))
def show(selection):
    # {"label": "ResNet & ViT", "sets": ["ResNet", "ViT"], "size": 2}
    return str(selection)


if __name__ == "__main__":
    app.run(debug=True)
```

`selected_intersection` updates when an intersection-size bar or a matrix dot
is clicked; `selected_sets` (a list of set names) updates when a set-size bar
is clicked.

### Just the figure

For notebooks, scripts, or static export, `create_upset` takes the same input
and returns a plain `plotly.graph_objects.Figure`. Pass a dataframe directly,
as with `UpSet`:

```python
from dash_upset import create_upset

fig = create_upset(df, sets=["ResNet", "ViT", "XGBoost"])
fig.show()
```

or pre-aggregated counts:

```python
from dash_upset import create_upset, from_counts

fig = create_upset(
    from_counts({
        "Action": 320, "Comedy": 290, "Drama": 410,
        "Action&Comedy": 84, "Action&Drama": 120, "Comedy&Drama": 96,
        "Action&Comedy&Drama": 40,
    }),
    title="Movie genres",
)
fig.show()
```

Element-level data uses the familiar
[`upsetplot`](https://upsetplot.readthedocs.io) conventions:

```python
from dash_upset import from_contents, from_indicators, from_memberships

from_memberships([("A",), ("A", "B"), ()])          # per-element set names
from_contents({"A": ["x", "y"], "B": ["y", "z"]})   # per-set element ids
from_indicators(boolean_dataframe)                  # rows = elements, columns = sets
```

`from_indicators` is dataframe-agnostic via
[narwhals](https://github.com/narwhals-dev/narwhals): pandas, Polars, PyArrow,
cuDF, and Modin frames (or a plain dict of boolean columns) all work, and
`dash-upset` itself depends on none of those libraries.

### Options

`UpSet` and `create_upset` take the same keywords, for example
`UpSet(data=df, sets=[...], sort_by="degree", sort_sets_by="name", theme="dark")`:

- **Counting:** `mode="distinct"` (default, exclusive intersections),
  `"intersect"`, or `"union"`.
- **Sorting:** `sort_by` (`"cardinality"`, `"degree"`, `"input"`) and
  `sort_sets_by` (`"cardinality"`, `"name"`, `"input"`); prefix with `-` to
  reverse.
- **Filtering:** `min_subset_size`, `max_subset_size`, `min_degree`,
  `max_degree`, `max_subsets`, `show_empty`.
- **Labels:** `show_counts`, `show_percentages`, `title`, axis titles, and a
  screen-reader `description` (generated automatically when omitted).
- **Look:** `theme` (`"light"`, `"dark"`, `"auto"`, plus colorblind-safe
  `okabe-ito`, `colorbrewer`, and `tol` variants), `color`, `orientation`
  (`"horizontal"` or `"vertical"`), `width`, `height`, `template`.
- **Selection (UpSet only):** `highlight_selection` and `selection_color`
  control how a clicked intersection or set is highlighted.

The full argument reference lives at
https://dash-upset.phylatech.com/reference.

## Contributing

Development setup, the docs workflow, and the commit conventions that drive
releases are in [CONTRIBUTING.md](./CONTRIBUTING.md).

## Prior art and credits

- [UpSet](https://upset.app) and the original research by Lex, Gehlenborg,
  et al. define the technique.
- [UpSet 2.0](https://github.com/visdesignlab/upset2) by the Visualization
  Design Lab (BSD-3-Clause) is the technique authors' interactive
  reimplementation.
- [UpSet.js](https://upset.js.org) by Samuel Gratzl is an interactive JS
  implementation (AGPLv3 / commercial).
- [`upsetplot`](https://upsetplot.readthedocs.io) by Joel Nothman (BSD-3-Clause)
  is the established matplotlib-based Python package; `dash-upset` mirrors its
  familiar data-input conventions.

## License

[MIT](./LICENSE) © Evan Roy Rees
