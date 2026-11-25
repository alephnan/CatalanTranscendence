"""Run both ordinary exhaustive suites with their three-coordinate native bins."""
from pathlib import Path
from tempfile import TemporaryDirectory
from outlier import HERE
import inverted_regression, mixed_regression
with TemporaryDirectory() as td:
    root=Path(td)
    for origin, new in [('mixed_join','mixed_box'),('inverted_three','inverted_box')]:
        (root/origin).symlink_to(HERE/new)
    inverted_regression.HERE=root
    mixed_regression.HERE=root
    inverted_regression.run()
    mixed_regression.regression()
