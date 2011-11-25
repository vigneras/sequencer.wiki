.. contents::
.. sectnums::

This page is dedicated to user rulesets. If you want to contribute
your own rulesets, create a directory in the wiki under ``rulesets/``
containing:

* your ruleset file which is normally in <confdir>/<rulesetname>.rs;

* your depsfinders scripts along with their dependencies if required;

* your action scripts if any;

* your guesser if relevant.

Then describe how to use those files in a separate section on this
page.

Parallel pings example
=====================

Find in ``rulesets/pings-example/`` the files relevant to the
``pings`` ruleset of the [[tutorial]].

How to use it:

* download the [[guesser|rulesets/pings-example/myguesser.py]] and save it somewhere (say: ``~/.local/dev/``)
* download the [[depsfinder|rulesets/pings-example/find_deps_for]] and save it somewhere (say: ``~/.local/bin/``)
* download the ``ping`` [[ruleset|rulesets/pings-example/ping.rs]] and save it in ``~/.sequencer/``

Edit the [[configuration file|Advanced#wiki-configuration-file]] ``~/.sequencer/config`` and change it so
the new guesser is taken into account. Change the line::

  guesser.module.name = sequencer.guesser

by::

  guesser.module.name = myguesser

Change your PATH and PYTHONPATH according to the location of your files::

  $ export PATH=~/.local/bin:$PATH
  $ export PYTHONPATH=~/.local/dev/

Check the ruleset checksum::

  $ sequencer dbchecksum ping
  ruleset |  name |                                                                                                                         checksum |
  -----------------------------------------------------------------------------------------------------------------------------------------------------
     ping |   cmd | cd67d6932094a13c4ecc9f473b9df0ede7c2b3089b26c10abe4af8c10bc808039ca849e08c8640e4ffd1c0d00de7634a14c1cc33cb2b4c0e078aee877a98f9a5 |
     ping | group | b5d275f3cced7f572b6627133152f967cf953c490c00ecce7a4db1f2853487715d9ff5e8479ebb2a519dd7921bd0fdbbca1639e634b7f2f64e99a9b29e10aee3 |
     ping | ----- | b6d03aa304d85393390dad43592c520731334f33208abafbadc06e3534f0228247a6c24dbcf4fa769028cdecee40dc54ebb97b798d9384345682f317eb1328a8 |

  $


*Note that the ruleset has been renamed into ``ping`` instead of
``pings``. In the tutorial we want to distinguish between the action
name (``ping``) and the ruleset name (``pings``) in order to prevent
confusion. At this stage, this is no more required.*

Execute::

 $ sequencer ping <host> <group>



