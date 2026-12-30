"""Exercise simultaneous claims without any API calls or live task data."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from carbon_workers import claim, publish
from episode_log import EpisodeLogger


def check():
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / '.workers').mkdir()
        tasks = [f'task{i}.json' for i in range(32)]
        (root / 'task0').mkdir()
        (root / 'task1').mkdir()
        (root / 'task1/result.json').write_text('{}')
        with ThreadPoolExecutor(max_workers=8) as pool:
            jobs = list(pool.map(lambda _: claim(root, tasks), range(64)))
        jobs = [job for job in jobs if job]
        assert len(jobs) == 30
        assert {job[0] for job in jobs} == set(tasks[2:])
        for path, work, dest in jobs:
            for stage in ('reserved', 'published'):
                if stage == 'published':
                    (work / 'events.jsonl').write_text('trace')
                    (work / 'result.json').write_text('{}')
                    publish(work, dest)
                try:
                    EpisodeLogger(str(dest))
                except PermissionError:
                    pass
                else:
                    raise AssertionError(f'Original runner could start {path} while {stage}')
            assert (dest / 'events.jsonl').read_text() == 'trace'
        assert claim(root, tasks) is None
    print('Passed concurrent claims, exclusion before and after publication, and restart checks.')


if __name__ == '__main__':
    check()
