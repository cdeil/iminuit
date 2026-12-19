from iminuit._deprecated import deprecated, deprecated_parameter
import pytest


def test_deprecated_func_1():
    @deprecated("bla")
    def func(x):
        pass

    with pytest.warns(
        FutureWarning,
        match="func is deprecated: bla",
    ):
        func(1)


def test_deprecated_func_2():
    @deprecated("bla", removal="1.0")
    def func(x):
        pass

    with pytest.warns(
        DeprecationWarning,
        match="func is deprecated and will be removed in version 1.0: bla",
    ):
        func(1)


def test_deprecated_func_3():
    @deprecated("bla", removal="1000.0")
    def func(x):
        pass

    with pytest.warns(
        FutureWarning,
        match="func is deprecated and will be removed in version 1000.0: bla",
    ):
        func(1)


def test_deprecated_func_keeps_docstring():
    # see item 28 in #1192
    @deprecated("bla")
    def func(x):
        """
        Do something.

        Parameters
        ----------
        x : float
            Some number.
        """

    @deprecated("bla")
    def func_without_doc(x):
        pass

    assert func.__doc__.startswith("func is deprecated: bla\n\nDo something.\n")
    assert "x : float" in func.__doc__
    assert func_without_doc.__doc__ == "func_without_doc is deprecated: bla"


def test_deprecated_parameter_conflict():
    # see item 28 in #1192
    @deprecated_parameter(foo="bar")
    def some_function(x, foo=None):
        return foo

    with pytest.raises(TypeError, match="'bar' is the deprecated name of 'foo'"):
        some_function(1, foo=2, bar=3)


def test_deprecated_parameter():
    @deprecated_parameter(foo="bar")
    def some_function(x, y, foo):
        pass

    some_function(1, 2, foo=3)

    with pytest.warns(
        FutureWarning,
        match="keyword 'bar' is deprecated, please use 'foo'",
    ):
        some_function(1, 2, bar=3)

    with pytest.raises(TypeError):
        some_function(x=1, baz=3, y=2)
