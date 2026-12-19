---
name: kubernetes-pod-crashloop
description: Diagnosi di pod in CrashLoopBackOff o OOMKilled. Usare quando l'alert riporta restart ripetuti o stato CrashLoopBackOff.
---

# Pod in CrashLoopBackOff

## Raccolta contesto (sola lettura)
1. Stato e ultimo motivo di terminazione: `kubectl describe pod <pod> -n <ns>`
2. Log del container precedente: `kubectl logs <pod> -n <ns> --previous --tail=200`
3. Eventi del namespace filtrati sul pod: `kubectl get events -n <ns> --field-selector involvedObject.name=<pod>`

## Ipotesi ordinate
- OOMKilled: confronta `resources.limits.memory` con l'uso reale
- Errore di configurazione: variabili d'ambiente o secret mancanti nei log
- Dipendenza non raggiungibile: errori di connessione nei log di avvio

## Output atteso
Per ogni ipotesi: evidenza trovata, livello di confidenza (alto/medio/basso), comando di verifica suggerito. Non eseguire comandi di modifica.
