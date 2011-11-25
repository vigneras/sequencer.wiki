#!/usr/bin/env python
# -*- coding: utf-8 -*-
###############################################################################
# Copyright (C) Bull S.A.S (2010, 2011)
# Contributor: Pierre Vignéras <pierre.vigneras@bull.net>

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 3 of the License, or
# (at your option) any later version.

# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.

# You should have received a copy of the GNU General Public License along
# with this program; if not, write to the Free Software Foundation, Inc.,
# 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.
###############################################################################
"""
An example of the sequencer.guesser implementation.
See sequencer tutorial for details:

 https://github.com/pv-bull/sequencer/wiki/Tutorial

This implementation returns:

x#fake@group if x is 'world', 'clients' or 'server'

x#ip@host otherwise.
"""
from ClusterShell.NodeSet import NodeSet

__author__ = "Pierre Vigneras"
__copyright__ = "Copyright (c) 2010 Bull S.A.S."
__credits__ = ["Pierre Vigneras"]

def get_guesser(param):
    """
    Returns a guesser related to the given parameter.
    """
    return Guesser(param)

class Guesser(object):
    """
    Basic Guesser implementation.
    """
    def __init__(self, param):
        """
        Use the class method get_guesser() instead.
        """
        pass

    def guess_type(self, components_list):
        """
        For the given list of components, return a tuple (result,
        unknown) where result is a map of dictionnary

        {category: {type: NodeSet}}

        and unknown are elements of the given components_list that
        should be considered unknown.

        This implementation will always return an empty unknown set.
        """
        (raw_names, sep, category) = components_list.partition('@')
        if len(category) == 0:
            category = None
        (names, sep, requested_type) = raw_names.partition('#')
        if len(requested_type) == 0:
            requested_type = None
        return self.fetch(NodeSet(names), category, requested_type)

    def fetch(self, nodeset, category, type):
        """
        For the given nodeset and category, return a tuple (result,
        unknown) where result is a map of dictionnary

        {category: {type : NodeSet}}

        and unknown are elements of the given nodeset that were not
        found.
        This implementation will always return an empty unknown set.
        """
        result = {}
        for name in nodeset:
            if name == "world" or name == "clients" or name == "servers":
                type_map = result.setdefault('group', dict())
                nodeset = type_map.setdefault('fake', NodeSet())
                nodeset.add(name)
                type_map['fake'] = nodeset
                result['group'] = type_map
            else:
                type_map = result.setdefault('host', dict())
                nodeset = type_map.setdefault('ip', NodeSet())
                nodeset.add(name)
                type_map['ip'] = nodeset
                result['host'] = type_map
        requested_set = NodeSet()
        return (result, requested_set)

