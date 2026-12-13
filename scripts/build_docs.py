"""Build tinkly's documentation locally without publishing it."""

import tyro
from reccy.documentation import Documentation

if __name__ == '__main__':
    index = tyro.cli(Documentation, prog='build_docs.py').build()
    print(f'Built and checked documentation: {index}')
