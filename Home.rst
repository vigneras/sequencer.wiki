Welcome to the sequencer wiki!
==============================
.. contents::

Overview
--------

The `sequencer <http://pv-bull.github.com/sequencer/index.html>`_ is
an open-source engine used by system administrators for the
computation and execution of sequences of actions over hardware or
software (for example powering on/off a whole cluster or a data-
center).

Installation
------------

Currently, the sequencer is not part of any distribution repository:
neither RedHat/Fedora nor Debian/Ubuntu nor Gentoo/Sabayon nor any
others. If you are a packager for such a distribution, you may
`contact <http://pv-bull.github.com/sequencer/index.html#contact>`_
us.

**With easy_install (standard case for normal users)**: 

    Stable releases of the sequencer are best installed via pip or
    easy_install since dependencies will be taken into account.  We
    recommend using the latest stable version of the sequencer.
    
    As root::
    
    # easy_install sequencer
    
    As a normal user::
    
    $ easy_install --user sequencer

**Using the tarball (for packagers mostly)**:

  Alternatively, you may download the latest tarball from
  https://github.com/pv-bull/sequencer/downloads
  
  Untar it::
  
  $ tar xvf sequencer-x.y.z.tar.gz -C /tmp
  
  Install it (as a normal user here)::
  
  $ cd /tmp/sequencer-x.y.z
  $ python setup.py install --user


At that stage, you should have a new command called
'sequencer'[#]_. Check its version::

  $ sequencer -V
  sequencer 1.6.1
  Copyright (C) 2009  Bull S. A. S.
  License GPLv3+: GNU GPL version 3 or later <http://gnu.org/licenses/gpl.html>.
  This is free software: you are free to change and redistribute it.
  There is NO WARRANTY, to the extent permitted by law.

  Originally written by Pierre Vignéras
  $


.. [#] If you install the package as a normal user, binaries are installed in ~/.local/bin.
   You might update your PATH before executing the command::

     $ export PATH=~/.local/bin:$PATH
     $ sequencer -V

Usage example: ping the world!
------------------------------

*In the following, we consider the sequencer has been installed as a normal user, not as the root user.*

Ruleset Creation
~~~~~~~~~~~~~~~~

The sequencer is an engine. It does not do anything by itself. It
should therefore be configured properly.

In this first example, we will define a new "command" (*ruleset* in
the sequencer terminology as we will see later) that will perform
multiple pings in parallel::

  $ sequencer dbcreate
  $ sequencer dbadd pping cmd ALL ALL 'ping -nq -c 1 %name' NONE NONE 'Parallel Ping'
  $ sequencer dbshow
  ruleset | name | types | filter |              action | depsfinder | dependson |      comments | 
  -------------------------------------------------------------------------------------------------
    pping |  cmd |   ALL |    ALL | ping -nq -c 1 %name |       NONE |      NONE | Parallel Ping | 
  
  $ 

The first instruction **dbcreate** creates the sequencer table. This
is where the engine stores its internal stuff. As you may guess,
**dbshow** displays the sequencer table. The second instruction
**dbadd** creates a new ruleset called 'pping'. For the moment,
consider a ruleset as a simple command understood by the
sequencer. The instruction **dbadd** requires various parameters::

  $ sequencer dbadd
  Usage: sequencer [options] dbadd ruleset name types filter action depsfinder dependson comments

  sequencer: error: dbadd: expected 8 arguments, given 0
  $

The main important stuff at this stage are the ruleset 'pping' and the
action: 'ping -nq -c 1 %name'. Basically, we specify ping to be quiet
(-q), to provide numerical output only (-n) and to send only 1
ECHO_REQUEST (see ping(8) for details). The string '%name' will be
replaced by the sequencer on execution.

Ruleset Execution
~~~~~~~~~~~~~~~~~

With such a configuration, the sequencer now understand our 'pping'
*ruleset* and list it as a *shortcut action*::

  $ sequencer 
  Usage: sequencer [global_options] <action> [action_options] <action parameters>
  
      <normal actions>:
          chain: Chain 'depmake', 'seqmake' and 'seqexec' actions.
          dbadd: Add a rule
          dbchecksum: Display ruleset checksums
          dbcopy: Copy a rule or a complete ruleset
          dbcreate: Create the sequencer table.
          dbdrop: Remove the sequencer table
          dbremove: Remove a rule or a complete ruleset
          dbshow: Show rulesets
          dbupdate: Update a rule
          depmake: Compute from the given ruleset the dependency graph of the given components.
          graphrules: Display the rules graph related to the given ruleset.
          knowntypes: Display the types known by the given ruleset.
          seqexec: Execute the given instructions sequence.
          seqmake: Compute an instructions sequence from the given dependency graph.
  
      <shortcut actions (equivalent to 'chain <shortcut>')>:
          pping
  
  sequencer: error: main: wrong number of arguments.
  $ 

So we can use the shortcut 'pping' directly as in::

  $ sequencer pping tx[1-3,99,102-105,202] [0-3].pool.ntp.org                                            
  tx1#exotic@alien/cmd: PING tx1 (67.215.77.132) 56(84) bytes of data.
  tx1#exotic@alien/cmd: 
  tx1#exotic@alien/cmd: --- tx1 ping statistics ---
  tx1#exotic@alien/cmd: 1 packets transmitted, 1 received, 0% packet loss, time 0ms
  tx1#exotic@alien/cmd: rtt min/avg/max/mdev = 51.825/51.825/51.825/0.000 ms
  tx3#exotic@alien/cmd: PING tx3 (67.215.77.132) 56(84) bytes of data.
  ...
  2.pool.ntp.org#exotic@alien/cmd: 
  ERROR - 2.pool.ntp.org#exotic@alien/cmd: [rc=1] [No output on stderr]
  0.pool.ntp.org#exotic@alien/cmd: PING 0.pool.ntp.org (89.188.26.129) 56(84) bytes of data.
  0.pool.ntp.org#exotic@alien/cmd: 
  0.pool.ntp.org#exotic@alien/cmd: --- 0.pool.ntp.org ping statistics ---
  0.pool.ntp.org#exotic@alien/cmd: 1 packets transmitted, 0 received, 100% packet loss, time 0ms
  0.pool.ntp.org#exotic@alien/cmd: 
  ERROR - 0.pool.ntp.org#exotic@alien/cmd: [rc=1] [No output on stderr]
  $

The input of a shortcut is a component list: a space separated list of
names containing a range expressed between brackets '[]'.

Ruleset Update
~~~~~~~~~~~~~~

Before understanding the output, we will slightly modify our action:
currently, ping is far too verbose for our purpose despite the quiet
flag (-q). We just want to know who is alive and who is
not. Therefore, instead of doing::

  ping -nq -c 1 %name

we will use something a bit more complex like::

  /bin/bash -c 'ping -nq -c 1 %name > /dev/null  && echo Alive || echo Unreachable'

By the way this will introduce how a ruleset can be modified using **dbupdate**::

  $ sequencer dbupdate
  Usage: sequencer [options] dbupdate [--nodeps] ruleset_name rule_name <column1>=<value1> <column2>=<value2>...
  
  sequencer: error: dbupdate: expected a minimum of 3 arguments, given 0
  $ 

So here, we do::

  $ sequencer dbupdate pping cmd action="/bin/bash -c 'ping -nq -c 1 %name > /dev/null  && echo Alive || echo Unreachable'"

And since we are only interested (currently) by ruleset and action,
specify those columns to **dbshow** so the display remains readable::

  $ sequencer dbshow --columns=ruleset,action
  ruleset |                                                                            action | 
  ----------------------------------------------------------------------------------------------
    pping | /bin/bash -c 'ping -nq -c 1 %name > /dev/null  && echo Alive || echo Unreachable' | 
  
  $ 

Back to the execution we now have a much better output::
  
  $ sequencer pping tx[1-3,99,102-105,202] [0-3].pool.ntp.org
  tx1#exotic@alien/cmd: Alive
  tx202#exotic@alien/cmd: Alive
  tx2#exotic@alien/cmd: Alive
  tx105#exotic@alien/cmd: Alive
  tx104#exotic@alien/cmd: Alive
  tx3#exotic@alien/cmd: Alive
  tx102#exotic@alien/cmd: Alive
  tx103#exotic@alien/cmd: Alive
  tx99#exotic@alien/cmd: Alive
  0.pool.ntp.org#exotic@alien/cmd: Alive
  2.pool.ntp.org#exotic@alien/cmd: Alive
  3.pool.ntp.org#exotic@alien/cmd: Alive
  1.pool.ntp.org#exotic@alien/cmd: Alive
  $ 

With a big list of components, the output may well become
unreadable. Using ClusterShell `clubak
<http://sourceforge.net/apps/trac/clustershell/wiki/ClubakCommand>`_
feature we might still have something readable::

  $ sequencer pping tx[1-255] [0-255].pool.ntp.org|clubak -c
  ---------------
  [0-255].pool.ntp.org#exotic@alien/cmd,tx[1-99,201-255]#exotic@alien/cmd (410)
  ---------------
   Alive
  ---------------
  tx[100-200]#exotic@alien/cmd (101)
  ---------------
   Unreachable
  $ 

Naming (guesser)
~~~~~~~~~~~~~~~~

You may wonder from where does this exotic@alien come from? In a big
set of components, given a simple component name such as host234, it
might not be easy to guess if the given component is a compute node, a
lustre metadata server, a login node, or it if hosts an NFS server
(daemon) or an Apache httpd server for example.

By the way, the sequencer main purpose is to compute an order of
execution between actions according to criteria attached to components
such as hosts, switch, pdu/talim, disk arrays and so on. 

Therefore, for each component given to the sequencer, a *type* and a
*category* is first guessed by a specific component called the
**guesser**. Those informations are used for defining an order between
different actions (more on that later).

Therefore, a component, from the sequencer point of view always has
the following format::

  name#type@category

Examples are:

  host23#compute@node
  tx23#login@computer
  da34#sfa10k@disk_array
  esw2-2#eth@switch
  cc3#compute@rack
  nfs1#nfsd@soft
  


By default, the sequencer provides a basic guesser that returns
*type=exotic* and *category=alien* for any component given.

Finally, when an action is executed on a component, it might produce
some output (on stdout and/or stderr). As we will see, a ruleset can
contain several rules. Each rule defines an action. Therefore, in
order to identify which action has produced a given output, the
sequencer uses the following format::

  name#type@category/rulename: output

In our case, we only have a single rule in our ruleset 'pping'. This
rule has been given the name 'cmd'. Hence the output shown above.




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



