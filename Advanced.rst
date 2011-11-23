Advanced Usage
==============

.. contents::

*In the following, we consider the sequencer has been installed as a
 normal user, not as the root user. See [[Installation]] for details.*

Configuration File
------------------

The behavior of the sequencer can be modified through its
configuration file called ``config``. This file is searched by the
sequencer in:

* ``/etc/sequencer/`` when installed system wide;
* ``~/.sequencer/`` when installed by the end user.

A configuration file template with default values is packaged within
the sequencer. You will find it at::

  <python_installation>/sequencer-*/conf/config

Do not modify this file. Instead, copy it to the configuration
directory (here, in the user home)::

  $ cp $(find /usr/lib*/python* ~/.local/lib*/python* -path '*sequencer-*/conf/config' 2>/dev/null') ~/.sequencer/config

and modify the copy::

  $ vi ~/.sequencer/config

The packaged ``config`` file is self-documented.


Implement a guesser
-------------------

The default guesser requires that you specify the type and the
category of each component names in the input list unless your ruleset
does not use type and categorie at all. This might be cumbersome. The
solution is to use your own guesser. This is a two steps process:

1. implement the ``get_guesser(param)`` function
2. tells the sequencer to use your guesser


First step: guesser implementation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

You first have to implement a function called ``get_guesser(param)``
in your own module (e.g. ``myguesser``). This sequencer will call this
function with a string parameter. This string can be anything you
want. For example, it can be a database name, where your guesser will
fetch types and categories.

Your function should then return an object that implements (`duck
typing <http://en.wikipedia.org/wiki/Duck_typing>`_) the ``Guesser``
interface defined in the sequencer API. This is where you will
implement your own business logic.

*Note: the guesser API documentation is available through pydoc*::

  $ pydoc sequencer.guesser

A trivial implementation is available
[[here|examples/myguesser.py]]. When one name in the input list is
just ``world``, ``clients`` or ``servers``, it expands it to
``world#fake@group``, ``clients#fake@group`` and
``servers#fake@group`` respectively. To test our guesser
implementation, do the following.

# [[Download|examples/myguesser]] and store it somewhere, say in
  ``/tmp``

# Test with the guesser script using our implementation::

  $ PYTHONPATH=/tmp guesser --module=myguesser world clients servers host[1-3]
  host1#ip@host
  host3#ip@host
  servers#fake@group
  clients#fake@group
  world#fake@group
  host2#ip@host
  $


Second step: configure the sequencer
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Once you have implemented your own guesser, you have to configure the
sequencer so it will use it instead of the default one. This is done
through the `configuration file`_. Follow the following steps:

In the `configuration file`_, modify lines::

  guesser.module.name = sequencer.guesser
  guesser.factory.params = None

Into:

  guesser.module.name = myguesser
  guesser.factory.params = None

If your implementation conforms to the guesser API, types and
categories should now reflect your owns. Of course, it is mandatory
that your implementation is known by python: an easy solution is to
update your PYTHONPATH accordingly before the execution of the
sequencer::

  $ export PYTHONPATH=$PYTHONPATH:~/.local/dev/my_guesser_impl_dir
  $ sequencer ...

