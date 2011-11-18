Welcome to the sequencer wiki!
==============================
.. contents::

Overview
--------

The sequencer is an open-source engine used by system administrators for the
computation and execution of sequences of actions over hardware or
software (for example powering on/off a whole cluster or a data-
center).

Installation
------------

Stable releases of the sequencer are best installed via pip or easy_install.
We recommend using the latest stable version of the sequencer.

As root::

# easy_install sequencer

As a normal user::

$ easy_install --user sequencer

Alternatively, you may download the latest tarball from
https://github.com/pv-bull/sequencer/downloads

Untar it::

$ tar xvf sequencer-x.y.z.tar.gz -C /tmp

Install it (as a normal user here)::

$ cd /tmp/sequencer-x.y.z
$ python setup.py install --user

At that stage, you should have a new command called 'sequencer'[#]_. Check its version::

  $ sequencer -V
  sequencer 1.6.1
  Copyright (C) 2009  Bull S. A. S.
  License GPLv3+: GNU GPL version 3 or later <http://gnu.org/licenses/gpl.html>.
  This is free software: you are free to change and redistribute it.
  There is NO WARRANTY, to the extent permitted by law.

  Originally written by Pierre Vignéras
  $


.. [#] If you install the package as a normal user, binaries are installed in ~/.local/bin.
   You might update your PATH therefore before executing the command::

     $ export PATH=~/.local/bin:$PATH
     $ sequencer -V

Usage example: ping the world!
------------------------------

*In the following, we consider the sequencer has been installed as a normal user, nos as the root user.*

The sequencer is an engine. It does not do anything by itself. It
should therefore be configured properly.

In this first example, we will define a new "action" (*ruleset* in the
sequencer terminology as we will see later) that will perform multiple
pings in parallel::

  $ sequencer dbcreate
  $ sequencer dbadd ping cmd ALL ALL 'ping -nq -c 1 %name' NONE NONE 'Ping anything'
  $ sequencer dbshow
  ruleset | name | types | filter |     action | depsfinder | dependson |      comments |
  ----------------------------------------------------------------------------------------
     ping |  cmd |   ALL |    ALL | ping -c 1 %name |       NONE |      NONE | Ping anything |

  $


The first instruction **dbcreate** create the sequencer table. This is
where the engine stores its internal stuff.

The second instruction **dbadd** creates a new ruleset called
'ping'. For the moment, consider a ruleset as a simple action. This
instruction requires various parameters::

  $ sequencer dbadd
  Usage: sequencer [options] dbadd ruleset name types filter action depsfinder dependson comments

  sequencer: error: dbadd: expected 8 arguments, given 0
  $

For the moment, the main important stuff are the ruleset 'ping' and
the action: 'ping -nq -c 1 %name'. Basically, we specify ping to be
quiet (-q), to provide numerical output only (-n) and to send only 1
ECHO_REQUEST (see ping(8) for details). The string '%name' will be
replaced by the sequencer on execution.

With such a configuration, you can ping various stuff::

  $ sequencer ping 192.168.1.[120-122,124] [0-3].pool.ntp.org
  192.168.1.120#exotic@alien/cmd: PING 192.168.1.120 (192.168.1.120) 56(84) bytes of data.
  192.168.1.120#exotic@alien/cmd:
  192.168.1.120#exotic@alien/cmd: --- 192.168.1.120 ping statistics ---
  192.168.1.120#exotic@alien/cmd: 1 packets transmitted, 1 received, 0% packet loss, time 0ms
  192.168.1.120#exotic@alien/cmd: rtt min/avg/max/mdev = 0.151/0.151/0.151/0.000 ms
  192.168.1.124#exotic@alien/cmd: PING 192.168.1.124 (192.168.1.124) 56(84) bytes of data.
  192.168.1.124#exotic@alien/cmd:
  192.168.1.124#exotic@alien/cmd: --- 192.168.1.124 ping statistics ---
  192.168.1.124#exotic@alien/cmd: 1 packets transmitted, 1 received, 0% packet loss, time 0ms
  192.168.1.124#exotic@alien/cmd: rtt min/avg/max/mdev = 0.224/0.224/0.224/0.000 ms
  0.pool.ntp.org#exotic@alien/cmd: PING 0.pool.ntp.org (85.17.239.174) 56(84) bytes of data.
  0.pool.ntp.org#exotic@alien/cmd:
  0.pool.ntp.org#exotic@alien/cmd: --- 0.pool.ntp.org ping statistics ---
  0.pool.ntp.org#exotic@alien/cmd: 1 packets transmitted, 1 received, 0% packet loss, time 0ms
  0.pool.ntp.org#exotic@alien/cmd: rtt min/avg/max/mdev = 70.173/70.173/70.173/0.000 ms
  1.pool.ntp.org#exotic@alien/cmd: PING 1.pool.ntp.org (109.72.80.61) 56(84) bytes of data.
  1.pool.ntp.org#exotic@alien/cmd:
  1.pool.ntp.org#exotic@alien/cmd: --- 1.pool.ntp.org ping statistics ---
  1.pool.ntp.org#exotic@alien/cmd: 1 packets transmitted, 1 received, 0% packet loss, time 0ms
  1.pool.ntp.org#exotic@alien/cmd: rtt min/avg/max/mdev = 119.709/119.709/119.709/0.000 ms
  3.pool.ntp.org#exotic@alien/cmd: PING 3.pool.ntp.org (85.12.35.12) 56(84) bytes of data.
  3.pool.ntp.org#exotic@alien/cmd:
  3.pool.ntp.org#exotic@alien/cmd: --- 3.pool.ntp.org ping statistics ---
  3.pool.ntp.org#exotic@alien/cmd: 1 packets transmitted, 1 received, 0% packet loss, time 0ms
  3.pool.ntp.org#exotic@alien/cmd: rtt min/avg/max/mdev = 117.566/117.566/117.566/0.000 ms
  192.168.1.121#exotic@alien/cmd: PING 192.168.1.121 (192.168.1.121) 56(84) bytes of data.
  192.168.1.121#exotic@alien/cmd:
  192.168.1.121#exotic@alien/cmd: --- 192.168.1.121 ping statistics ---
  192.168.1.121#exotic@alien/cmd: 1 packets transmitted, 0 received, +1 errors, 100% packet loss, time 0ms
  192.168.1.121#exotic@alien/cmd:
  ERROR - 192.168.1.121#exotic@alien/cmd: [rc=1] [No output on stderr]
  192.168.1.122#exotic@alien/cmd: PING 192.168.1.122 (192.168.1.122) 56(84) bytes of data.
  192.168.1.122#exotic@alien/cmd:
  192.168.1.122#exotic@alien/cmd: --- 192.168.1.122 ping statistics ---
  192.168.1.122#exotic@alien/cmd: 1 packets transmitted, 0 received, +1 errors, 100% packet loss, time 0ms
  192.168.1.122#exotic@alien/cmd:
  ERROR - 192.168.1.122#exotic@alien/cmd: [rc=1] [No output on stderr]
  2.pool.ntp.org#exotic@alien/cmd: PING 2.pool.ntp.org (89.188.26.129) 56(84) bytes of data.
  2.pool.ntp.org#exotic@alien/cmd:
  2.pool.ntp.org#exotic@alien/cmd: --- 2.pool.ntp.org ping statistics ---
  2.pool.ntp.org#exotic@alien/cmd: 1 packets transmitted, 0 received, 100% packet loss, time 0ms
  2.pool.ntp.org#exotic@alien/cmd:
  ERROR - 2.pool.ntp.org#exotic@alien/cmd: [rc=1] [No output on stderr]
  $


The sequencer now sees our 'ping' *ruleset* as a *shortcut
action*. The input of this shortcut is a component list: a space
separated list of names containing a range expressed between brackets
'[]'.

Before understanding the output, we will modify slightly our
action. Currently, ping is far too verbose for our purpose: knowing
who is alive and who is not. Therefore, instead of doing::

  ping -nq -c 1 %name

we will use something like::

  /bin/bash -c 'ping -nq -c 1 %name > /dev/null  && echo "Alive" || echo "Unreachable"'

By the way this will introduce how the sequencer can be modified. Currently, we still have::


  $ sequencer dbshow
  ruleset | name | types | filter |          action | depsfinder | dependson |      comments |
  ---------------------------------------------------------------------------------------------
     ping |  cmd |   ALL |    ALL | ping -c 1 %name |       NONE |      NONE | Ping anything |

  $

Changing the action is done with the **dbupdate** action::

  $ sequencer dbupdate ping cmd action="/bin/bash -c 'ping -nq -c 1 %name > /dev/null  && echo Alive || echo Unreachable'"
  $ sequencer dbshow
  ruleset | name | types | filter |                                                                            action | depsfinder | dependson |      comments |
  ---------------------------------------------------------------------------------------------------------------------------------------------------------------
   ping |  cmd |   ALL |    ALL | /bin/bash -c 'ping -nq -c 1 %name > /dev/null  && echo Alive || echo Unreachable' |       NONE |      NONE | Ping anything |

  $

The execution now gives::


  $ sequencer ping 192.168.1.[120-122,124] [0-3].pool.ntp.org
  192.168.1.121#exotic@alien/cmd: Unreachable
  192.168.1.124#exotic@alien/cmd: Unreachable
  192.168.1.122#exotic@alien/cmd: Unreachable
  192.168.1.120#exotic@alien/cmd: Unreachable
  2.pool.ntp.org#exotic@alien/cmd: Unreachable
  1.pool.ntp.org#exotic@alien/cmd: Unreachable
  3.pool.ntp.org#exotic@alien/cmd: Unreachable
  0.pool.ntp.org#exotic@alien/cmd: Unreachable
  $






Comparison with other products
-------------------------------
Capistrano
~~~~~~~~~~
Fabric
~~~~~~
Func
~~~~
Puppet
~~~~~~
Chief
~~~~~




