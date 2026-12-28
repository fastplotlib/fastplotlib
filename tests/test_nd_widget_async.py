from concurrent.futures import ThreadPoolExecutor

from fastplotlib.widgets.nd_widget._async import run_in_thread_pool, run_sync


def test_run_sync_awaits_a_thread_pool_result():
    # run_sync drives the coroutine with asyncio, where rendercanvas >= 3 refuses its own Event
    with ThreadPoolExecutor(max_workers=1) as executor:
        assert run_sync(run_in_thread_pool(executor, sum, [3, 4])) == 7
