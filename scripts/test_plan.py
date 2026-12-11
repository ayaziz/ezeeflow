"""Plan contract and GitHub payload rendering tests; no external writes."""
import contextlib
import io
import unittest
from unittest import mock
import plan_check
import publish_plan


class PlanTests(unittest.TestCase):
    def test_publication_rejects_uncommitted_prompt_source(self):
        import pathlib
        import tempfile
        import subprocess
        with tempfile.TemporaryDirectory() as folder:
            root=pathlib.Path(folder)
            paths=['docs/plan/BACKLOG.json','docs/plan/README.md','docs/plan/COPILOT_EXECUTION.md',
                   'docs/spec/DECISION_RECOMMENDATIONS.md','docs/plan/tasks/TASK-001.md']
            for path in paths:
                (root/path).parent.mkdir(parents=True,exist_ok=True)
                (root/path).write_bytes(b'original')
            plan={'tasks':[{'id':'TASK-001'}]}
            with mock.patch.object(publish_plan,'ROOT',root), mock.patch.object(subprocess,'check_output',return_value=b'original'):
                frozen=publish_plan.publication_sources(plan,'a'*40)
                self.assertEqual(frozen[paths[-1]],'original')
                (root/paths[-1]).write_bytes(b'uncommitted instructions')
                with self.assertRaises(ValueError):
                    publish_plan.publication_sources(plan,'a'*40)

    def test_plan_dependencies_and_scope(self):
        with contextlib.redirect_stdout(io.StringIO()):
            plan = plan_check.check()
        self.assertEqual(len(plan['tasks']),30)
        self.assertTrue(all(t['execution_authorized'] is False for t in plan['tasks']))

    def test_rendered_tasks_include_full_prompts_and_live_links(self):
        with contextlib.redirect_stdout(io.StringIO()):
            plan = plan_check.check()
        urls = {t['id']:f'https://github.com/ayaziz/ezeeflow/issues/{n+100}' for n,t in enumerate(plan['tasks'])}
        rendered = list(publish_plan.records(plan,'a'*40,urls))
        self.assertEqual(len(rendered),41)
        self.assertEqual(len({r[0] for r in rendered}),41)
        tasks = {t['id']:t for t in plan['tasks']}
        for key,title,body,labels in rendered:
            self.assertIn('Planning only',body)
            if key in tasks:
                self.assertIn('Orchestrator execution prompt',body)
                self.assertIn('BLOCKED_PROVIDER_DELEGATION',body)
                self.assertIn('execution_authorized=false',body)
                for dep in tasks[key]['dependencies']:
                    self.assertIn(urls[dep],body)
                if tasks[key]['kind']=='implementation':
                    self.assertIn('blocked-implementation',labels)

    def test_rendering_uses_only_frozen_manifest_and_prompts(self):
        with contextlib.redirect_stdout(io.StringIO()):
            plan = plan_check.check()
        names=['docs/plan/BACKLOG.json']+[f'docs/plan/tasks/{t["id"]}.md' for t in plan['tasks']]
        frozen={name:(publish_plan.ROOT/name).read_text(encoding='utf-8') for name in names}
        with (mock.patch('pathlib.Path.read_bytes',side_effect=AssertionError('unfrozen bytes read')),
              mock.patch('pathlib.Path.read_text',side_effect=AssertionError('unfrozen text read'))):
            self.assertEqual(len(list(publish_plan.records(plan,'a'*40,frozen=frozen))),41)


if __name__=='__main__':
    unittest.main()
