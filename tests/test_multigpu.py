import pytest
import graphics.multigpu as mod

CASES = [
    ("mgp_cross_adapter_sync", (1,)),
    ("mgp_fence_wait_complete", (1,)),
    ("mgp_resource_mirror", (1,)),
    ("mgp_load_aware_schedule", (1,)),
    ("mgp_single_gpu_fallback", (1,)),
    ("mgp_frame_boundary_switch", (1,)),
    ("mgp_afr_graph", (1,)),
    ("load_multigpu", (1,)),
    ("render_multigpu", (1,)),
    ("present_multigpu", (1,)),
    ("validate_multigpu", (1,)),
    ("metrics_multigpu", (1,)),
    ("audit_multigpu", (1,)),
    ("fallback_multigpu", (1,)),
    ("determinism_multigpu", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
