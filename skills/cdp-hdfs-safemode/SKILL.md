---
name: cdp-hdfs-safemode
description: Diagnosi di cluster HDFS in SafeMode. Usare quando l'alert riporta "HDFS is in SafeMode" o "HDFS is in SafeMode and cannot be written to".
---

# Cluster HDFS in SafeMode
## Raccolta contesto (sola lettura)
1. Stato del cluster: `curl -s -u <user>:<pass> "https://<cm-host>:7183/api/v40/clusters/<cluster>/services/hdfs/roles?roleType=NAMENODE" | jq -r '.[0].roleState'`
2. Stato del filesystem: `curl -s -u <user>:<pass> "https://<cm-host>:7183/api/v40/clusters/<cluster>/services/hdfs/roles?roleType=NAMENODE" | jq -r '.[0].roleState'`
3. Eventi recenti: `curl -s -u <user>:<pass> "https://<cm-host>:7183/api/v40/clusters/<cluster>/services/hdfs/roles?roleType=NAMENODE" | jq -r '.[0].roleState'`
4. Log del NameNode: `curl -s -u <user>:<pass> "https://<cm-host>:7183/api/v40/clusters/<cluster>/services/hdfs/roles?roleType=NAMENODE" | jq -r '.[0].roleState'`

# Ipotesi ordinate
- Il cluster è in SafeMode a causa di un numero insufficiente di DataNode attivi

# Output atteso
Per ogni ipotesi: evidenza trovata, livello di confidenza (alto/medio/basso), comando di verifica suggerito. Non eseguire comandi di modifica.