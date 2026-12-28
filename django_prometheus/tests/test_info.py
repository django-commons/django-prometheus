from django import VERSION, get_version
from prometheus_client import REGISTRY

from django_prometheus.conf import NAMESPACE


def test_info_metric():
    major, minor, patch = VERSION[:3]
    name = f"{NAMESPACE}_django_info" if NAMESPACE else "django_info"
    labels = {
        "major": str(major),
        "minor": str(minor),
        "patchlevel": str(patch),
        "version": get_version(),
    }
    assert REGISTRY.get_sample_value(name, labels) == 1.0
