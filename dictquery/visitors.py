from datetime import datetime
import fnmatch
import operator
import re

from dictquery.exceptions import DQException, DQEvaluationError
from dictquery.datavalue import query_value, DataQueryItem
from dictquery.parsers import (
    AndExpression, OrExpression, NotExpression,
    KeyExpression, VALUE_EXPRESSIONS,
)


class DataQueryVisitor:
    """Default data visitor. Evaluates to `True` or `False`. Checks if `data` satisfies `ast`"""
    def __init__(self, ast, use_nested_keys=True,
                 key_separator='.', case_sensitive=True,
                 raise_keyerror=False):
        self.use_nested_keys = use_nested_keys
        self.key_separator = key_separator
        self.raise_keyerror = raise_keyerror
        self.case_sensitive = case_sensitive
        self.ast = ast
        self.data = None

    def _get_dict_value(self, dict_key):
        pass

    def evaluate(self, data):
        pass

    def match(self, data):
        pass

    def visit_lt(self, expr):
        pass

    def visit_lte(self, expr):
        pass

    def visit_gt(self, expr):
        pass

    def visit_gte(self, expr):
        pass

    def visit_equal(self, expr):
        pass

    def visit_notequal(self, expr):
        pass

    def visit_contains(self, expr):
        pass

    def visit_in(self, expr):
        pass

    def visit_match(self, expr):
        pass

    def visit_like(self, expr):
        pass

    def visit_key(self, expr):
        pass

    def visit_number(self, expr):
        pass

    def visit_boolean(self, expr):
        pass

    def visit_string(self, expr):
        pass

    def visit_now(self, expr):
        pass

    def visit_none(self, expr):
        pass

    def visit_regexp(self, expr):
        pass

    def visit_array(self, expr):
        pass

    def visit_not(self, expr):
        pass

    def visit_and(self, expr):
        pass

    def visit_or(self, expr):
        pass


class MongoQueryVisitor:
    """Visitor converts `ast` to mongo query object"""
    def __init__(self, ast, case_sensitive=True):
        self.case_sensitive = case_sensitive
        self.ast = ast

    def _get_binary_operands(self, expr):
        pass

    def _get_and_or_operands(self, expr):
        pass

    def evaluate(self):
        pass

    def visit_lt(self, expr):
        pass

    def visit_lte(self, expr):
        pass

    def visit_gt(self, expr):
        pass

    def visit_gte(self, expr):
        pass

    def visit_equal(self, expr):
        pass

    def visit_notequal(self, expr):
        pass

    def visit_contains(self, expr):
        pass

    def visit_in(self, expr):
        pass

    def visit_match(self, expr):
        pass

    def visit_like(self, expr):
        pass

    def visit_key(self, expr):
        pass

    def visit_number(self, expr):
        pass

    def visit_boolean(self, expr):
        pass

    def visit_string(self, expr):
        pass

    def visit_now(self, expr):
        pass

    def visit_none(self, expr):
        pass

    def visit_regexp(self, expr):
        pass

    def visit_array(self, expr):
        pass

    def visit_not(self, expr):
        # not (x and y) = not x or not y
        pass

    def visit_and(self, expr):
        pass

    def visit_or(self, expr):
        pass
