"""Check catalog data and plan references without loading submissions."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GOALS = ('strict', 'idiomatic', 'optimized')
SUPPORT = ('native', 'standard-library', 'third-party', 'partial', 'experimental',
           'unsupported', 'unknown')
SUFFIX = {'c': '.c', 'python': '.py'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_object(pairs):
    """Reject duplicate JSON keys before a decoder can discard them."""
    result = {}
    for key, value in pairs:
        require(key not in result, f'duplicate JSON field: {key}')
        result[key] = value
    return result


def load(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'), object_pairs_hook=unique_object)


def fields(row, names):
    require(isinstance(row, dict) and row.keys() == set(names.split()),
            f'expected fields: {names}')


def text(value, field):
    require(isinstance(value, str) and value.strip(), f'expected nonempty {field}')
    return value


def identifier(value):
    require(re.fullmatch('[a-z][a-z0-9-]{0,63}', text(value, 'ID')), f'invalid ID: {value}')
    return value


def version(value):
    require(type(value) is int and 1 <= value <= 2147483647, 'invalid kernel version')
    return value


def rows(record, key):
    items = record[key]
    require(isinstance(items, list) and items, f'expected nonempty array: {key}')
    return items


def add(seen, key):
    require(key not in seen, f'duplicate entry: {key}')
    seen.add(key)


def check_file(name, suffix):
    """Accept only regular files under kernels with no traversal or symlinks."""
    require(re.fullmatch(r'kernels/(?:[a-z0-9-]+/)*[a-z0-9-]+\.[a-z]+', text(name, 'path')),
            f'invalid path: {name}')
    path = ROOT / name
    require(path.suffix == suffix and path.resolve() == path and path.is_file(),
            f'missing or invalid {suffix} file: {name}')
    size = path.stat().st_size
    require(size > 0 and (suffix == '.md' or size <= 1000), f'invalid file size: {name}')


def check_claims(language):
    features = set()
    for claim in rows(language, 'claims'):
        fields(claim, 'feature support note evidence')
        add(features, identifier(claim['feature']))
        require(claim['support'] in SUPPORT, 'unknown support level')
        text(claim['note'], 'claim note')
        url = text(claim['evidence'], 'evidence')
        require(re.fullmatch(r'https://(?:[A-Za-z0-9-]+\.)+[A-Za-z]+(?:/[^\s]*)?', url),
                f'invalid evidence URL: {url}')


def check_sum(workload):
    values = workload['input']
    expected = workload['expected']
    require(isinstance(values, list) and len(values) < 2**32, 'invalid sum-u32 input')
    require(all(type(x) is int and 0 <= x < 2**32 for x in values), 'invalid u32 value')
    require(type(expected) is int and sum(values) == expected,
            f"incorrect sum for {workload['id']}")


def check_catalog(catalog):
    """Return the workload IDs and language/goal pairs for each specification."""
    fields(catalog, 'schema languages kernels')
    require(type(catalog['schema']) is int and catalog['schema'] == 1, 'invalid catalog schema')
    languages = set()
    for language in rows(catalog, 'languages'):
        fields(language, 'id name version claims')
        add(languages, identifier(language['id']))
        text(language['name'], 'language name')
        text(language['version'], 'language version')
        check_claims(language)

    index = {}
    for kernel in rows(catalog, 'kernels'):
        fields(kernel, 'id name version kind categories summary spec workloads implementations')
        key = identifier(kernel['id']), version(kernel['version'])
        require(key not in index, f'duplicate kernel version: {key}')
        require(key == ('sum-u32', 1) and kernel['kind'] == 'task', f'unknown task: {key}')
        text(kernel['name'], 'kernel name')
        text(kernel['summary'], 'summary')
        check_file(kernel['spec'], '.md')
        categories = set()
        for category in rows(kernel, 'categories'):
            add(categories, identifier(category))

        workloads = set()
        for workload in rows(kernel, 'workloads'):
            fields(workload, 'id input expected')
            add(workloads, identifier(workload['id']))
            check_sum(workload)

        implementations = set()
        for impl in rows(kernel, 'implementations'):
            fields(impl, 'language goal source')
            lang = identifier(impl['language'])
            require(lang in languages and lang in SUFFIX, f'unknown source language: {lang}')
            require(impl['goal'] in GOALS, 'unknown implementation goal')
            add(implementations, (lang, impl['goal']))
            check_file(impl['source'], SUFFIX[lang])
        index[key] = workloads, implementations
    return index


def check_plan(plan, index):
    fields(plan, 'schema kernel version workload language goal target isa threads')
    for key in ('schema', 'threads'):
        require(type(plan[key]) is int and plan[key] == 1, f'invalid plan {key}')
    require(plan['target'] == 'linux-x86_64', 'invalid plan target')
    require(plan['isa'] in ('x86-64-v1', 'x86-64-v2', 'x86-64-v3', 'x86-64-v4', 'native'),
            'invalid plan ISA')
    require(plan['goal'] in GOALS, 'invalid plan goal')
    spec = identifier(plan['kernel']), version(plan['version'])
    require(spec in index, f'unknown plan kernel version: {spec}')
    workloads, implementations = index[spec]
    require(identifier(plan['workload']) in workloads, 'unknown workload for plan kernel')
    pair = identifier(plan['language']), plan['goal']
    require(pair in implementations, f'no implementation for {pair} in {spec}')


if __name__ == '__main__':
    try:
        check_plan(load('examples/plan.json'), check_catalog(load('catalog.json')))
    except (ValueError, OSError) as error:
        raise SystemExit(f'validation failed: {error}')
    print('Catalog and example plan are valid.')
