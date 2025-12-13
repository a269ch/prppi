#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import click

from prppi import sort_defined_interface
from prppi.settings import SIDE_1, SIDE_2


GROUPS = None


@click.command()
@click.argument('pdb', nargs=1, required=True)
@click.option('--side_1', '-s1', default=SIDE_1, show_default=True)
@click.option('--side_2', '-s2', default=SIDE_2, show_default=True)
@click.option('--cutoff', default=5.0, show_default=True)
@click.option('--groups', default=GROUPS, show_default=True)
def cli(pdb, side_1, side_2, cutoff, groups):
    """ Program for protein redesign to increase affinity of protein protein interaction. """
    sorted_json = sort_defined_interface.run(pdb, side_1, side_2, cutoff, groups)
    input('The calculation of the data is finished, press Enter to see the result')
    click.edit(filename=sorted_json, editor='nano')


if __name__ == '__main__':
    cli()
