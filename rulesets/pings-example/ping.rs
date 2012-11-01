[cmd]
types = ALL
filter = %id !~ .*fake@group$
action = /bin/bash -c 'ping -nq -c 1 %name > /dev/null  && echo Alive || echo Unreachable'
depsfinder = None
dependson = None
comments = Parallel Ping

[group]
types = fake@group
filter = ALL
action = None
depsfinder = find_ping_group %id
dependson = cmd,group
comments = Grouping IPs

