from agent.sources.cloudera import ClouderaSource

# Payload di TEST, non reale. Sostituire con il payload catturato dal bridge.
TEST_PAYLOAD = {
    "eventCode": "EV_SERVICE_HEALTH_BAD",
    "alertName": "Service health is bad",
    "severity": "CRITICAL",
    "environment": "collaudo",
    "clusterName": "cluster-collaudo-01",
    "serviceName": "HDFS",
    "roleName": "hdfs-DATANODE-a1b2c3d4",
    "hostname": "<HOST>",
    "timestamp": "2026-12-19T09:30:00Z",
    "content": "Health test failed for role hdfs-DATANODE-a1b2c3d4: DataNode has low available disk space on /data/1.",
}


def test_cloudera_parse_maps_fields():
    alerts = ClouderaSource().parse(TEST_PAYLOAD)
    assert len(alerts) == 1
    a = alerts[0]
    assert a.source == "cloudera"
    assert a.title == "Service health is bad"
    assert a.severity == "critical"
    assert a.cluster == "cluster-collaudo-01"
    assert a.resource == "HDFS"
    assert "low available disk space" in a.description
