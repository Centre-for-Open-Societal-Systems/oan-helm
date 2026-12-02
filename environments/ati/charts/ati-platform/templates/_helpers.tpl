{{- define "ati.keep" -}}
helm.sh/resource-policy: keep
{{- end -}}

{{- /* One PgBouncer setting value: numbers without exponent, booleans as 1/0, single quotes around text with spaces
     (the [databases] connection strings need that). */ -}}
{{- define "ati.dbRouter.value" -}}
{{- if kindIs "float64" . -}}{{ int64 . }}
{{- else if kindIs "bool" . -}}{{ ternary "1" "0" . }}
{{- else if contains " " (toString .) -}}'{{ . }}'
{{- else -}}{{ . }}
{{- end -}}
{{- end -}}

{{- /* The server of one dbRouter.databases entry (short form: the value; long form: its `server`). */ -}}
{{- define "ati.dbRouter.serverOf" -}}
{{- if kindIs "map" . -}}{{ get . "server" | toString }}{{- else -}}{{ toString . }}{{- end -}}
{{- end -}}

{{- /* Checks the dbRouter values; renders nothing. */ -}}
{{- define "ati.dbRouter.validate" -}}
{{- $r := .Values.dbRouter -}}
{{- if not (regexMatch "^[a-z_][a-z0-9_]*$" $r.auth.user) -}}
{{- fail (printf "dbRouter.auth.user %q: lower-case letters, digits and _ only" $r.auth.user) -}}
{{- end -}}
{{- range $name, $s := $r.servers -}}
{{- if not (regexMatch "^[a-z][a-z0-9_]*$" $name) -}}
{{- fail (printf "dbRouter.servers: name %q: lower-case letters, digits and _ only" $name) -}}
{{- end -}}
{{- if not (and $s.host $s.port) -}}
{{- fail (printf "dbRouter.servers.%s needs host and port" $name) -}}
{{- end -}}
{{- if and $r.setup.enabled (not $s.adminSecret) -}}
{{- fail (printf "dbRouter.servers.%s needs adminSecret (its postgres password, for the setup Job)" $name) -}}
{{- end -}}
{{- end -}}
{{- range $db, $d := $r.databases -}}
{{- if not (regexMatch "^[A-Za-z0-9_]+$" $db) -}}
{{- fail (printf "dbRouter.databases: name %q: letters, digits and _ only" $db) -}}
{{- end -}}
{{- $server := include "ati.dbRouter.serverOf" $d -}}
{{- if not (hasKey $r.servers $server) -}}
{{- fail (printf "dbRouter.databases.%s names server %q, which is not in dbRouter.servers" $db $server) -}}
{{- end -}}
{{- if kindIs "map" $d -}}
{{- range $k := list "host" "port" "auth_user" "auth_dbname" "user" "password" -}}
{{- if hasKey $d $k -}}
{{- fail (printf "dbRouter.databases.%s.%s is set by the chart (from its server)" $db $k) -}}
{{- end -}}
{{- end -}}
{{- end -}}
{{- end -}}
{{- range $k := list "listen_addr" "listen_port" "unix_socket_dir" "auth_type" "auth_file" "auth_query" "auth_user" "auth_dbname" -}}
{{- if hasKey $r.pgbouncer $k -}}
{{- fail (printf "dbRouter.pgbouncer.%s is set by the chart" $k) -}}
{{- end -}}
{{- end -}}
{{- end -}}
