---
name: cdp-ranger-policy-debug
description: Diagnosi di policy Ranger non applicate. Usare quando l'alert riporta "Ranger policy not applied" o "Ranger policy not enforced".
---

# Policy Ranger non applicate
## Raccolta contesto (sola lettura)
1. Stato del servizio Ranger: `curl -s -u <user>:<pass> "https://<cm-host>:7183/api/v40/clusters/<cluster>/services/ranger/roles?roleType=RANGER_ADMIN" | jq -r '.[0].roleState'`
2. Stato del servizio Hive: `curl -s -u <user>:<pass> "https://<cm-host>:7183/api/v40/clusters/<cluster>/services/hive/roles?roleType=HIVE_SERVER" | jq -r '.[0].roleState'`
3. Stato del servizio HDFS: `curl -s -u <user>:<pass> "https://<cm-host>:7183/api/v40/clusters/<cluster>/services/hdfs/roles?roleType=NAMENODE" | jq -r '.[0].roleState'`
4. Stato del servizio YARN: `curl -s -u <user>:<pass> "https://<cm-host>:7183/api/v40/clusters/<cluster>/services/yarn/roles?roleType=RESOURCEMANAGER" | jq -r '.[0].roleState'`
5. Stato del servizio Knox: `curl -s -u <user>:<pass> "https://<cm-host>:7183/api/v40/clusters/<cluster>/services/knox/roles?roleType=KNOX_GATEWAY" | jq -r '.[0].roleState'`
6. Stato del servizio Atlas: `curl -s -u <user>:<pass> "https://<cm-host>:7183/api/v40/clusters/<cluster>/services/atlas/roles?roleType=ATLAS_SERVER" | jq -r '.[0].roleState'`
7. Stato del servizio Solr: `curl -s -u <user>:<pass> "https://<cm-host>:7183/api/v40/clusters/<cluster>/services/solr/roles?roleType=SOLR_SERVER" | jq -r '.[0].roleState'`

# Ipotesi ordinate
- Il servizio Ranger non è in esecuzione o non è raggiungibile
- Il servizio Hive non è in esecuzione o non è raggiungibile
- Il servizio HDFS non è in esecuzione o non è raggiungibile
- Il servizio YARN non è in esecuzione o non è raggiungibile
- Il servizio Knox non è in esecuzione o non è raggiungibile
- Il servizio Atlas non è in esecuzione o non è raggiungibile
- Il servizio Solr non è in esecuzione o non è raggiungibile

# Output atteso
Per ogni ipotesi: evidenza trovata, livello di confidenza (alto/medio/basso), comando di verifica suggerito. Non eseguire comandi di modifica.

