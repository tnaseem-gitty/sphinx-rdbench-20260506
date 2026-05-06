from marshmallow.fields import TimeDelta
from datetime import timedelta
from sphinx.application import Sphinx

__version__ = '1.0'

def round_timedelta(td):
    return timedelta(microseconds=round(td.total_seconds() * 1e6))

class RoundedTimeDelta(TimeDelta):
    def _serialize(self, value, attr, obj, **kwargs):
        if value is None:
            return None
        value = round_timedelta(value)
        base_unit = timedelta(**{self.precision: 1})
        return int(round(value.total_seconds() / base_unit.total_seconds()))

def subst_vars_replace(app: Sphinx, docname, source):
    result = source[0]
    result = result.replace("&REPLACE_ME;", "REPLACED")
    source[0] = result

def setup(app: Sphinx):
    app.connect('source-read', subst_vars_replace)
    return dict(
        version=__version__,
        parallel_read_safe=True,
        parallel_write_safe=True
    )
