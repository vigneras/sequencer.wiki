Use your own guesser
---------------------------------------

The default guesser often requires that you specify the type and the
category of each component names in the input list. This might be
cumbersome. The solution is to use your own guesser. This is a two
steps process:

1. implement the ``get_guesser(param)`` function
2. tells the sequencer to use your guesser


First step: guesser implementation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

You first have to implement a function called ``get_guesser(param)``
in your own module (e.g. ``myguesser``). This sequencer will call this
function with a string parameter. This string can be anything you
want. For example, it can be a database name, where your guesser will
fetch types and categories.

Your function should then return an object that implements the
``Guesser`` interface defined in the sequencer API. This is where you
will implement your own business logic.

*Note: the guesser API documentation is available through pydoc*::

  pydoc sequencer.guesser

As an example, consider the following implementation:



Second step: configure the sequencer
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Once you have implemented your own guesser, you have to configure the
sequencer so it will use it instead of the default one. This is done
through the `Configuration File`_.

In this file, modify lines::

  guesser.module.name = sequencer.guesser
  guesser.factory.params = None

Into:

  guesser.module.name = myguesser
  guesser.factory.params = Your Params

If your implementation conforms to the guesser API, types and
categories should now reflect your owns.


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
