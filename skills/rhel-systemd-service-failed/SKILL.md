---
name: rhel-systemd-service-failed
description: Diagnosi di servizio systemd fallito. Usare quando l'alert riporta "systemd service failed" o "systemd service not running".
---

# Servizio systemd fallito

## Raccolta contesto (sola lettura)
1. Stato del servizio: `systemctl status <service>`
2. Log del servizio: `journalctl -u <service> --no-pager --since "1 hour ago"`
3. Log di sistema: `journalctl -xe --no-pager --since "1 hour ago"`

## Ipotesi ordinate
- Il servizio è stato arrestato manualmente o da un altro processo
- Il servizio ha incontrato un errore di configurazione o dipendenza mancante
- Il servizio ha esaurito le risorse (CPU, memoria) o ha subito un crash
- Il servizio è stato disabilitato o mascherato

## Output atteso
Per ogni ipotesi: evidenza trovata, livello di confidenza (alto/medio/basso), comando di verifica suggerito. Non eseguire comandi di modifica.