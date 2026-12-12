"""Negative-path contract tests for orchestration, using disposable fixture repositories."""
import copy
import json
import pathlib
import shutil
import tempfile
import unittest
import orchestrate as o


class PacketTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = pathlib.Path(self.temp.name)
        for path in ['.ai', '.codex', '.github', '.claude/agents', '.agents', 'scripts', 'docs/spec', 'docs/product', 'docs/design', 'docs/brand']:
            shutil.copytree(o.ROOT/path, self.root/path, dirs_exist_ok=True)
        shutil.copy(o.ROOT/'AGENTS.md', self.root/'AGENTS.md')
        shutil.copy(o.ROOT/'MANIFEST.json', self.root/'MANIFEST.json')
        shutil.copy(o.ROOT/'CLAUDE.md', self.root/'CLAUDE.md')
        # Each test controls its own activation and delivery scope.
        state_path=self.root/'.ai/state/project.json'
        state=json.loads(state_path.read_text(encoding='utf-8'))
        state['implementation_authorized']=False
        state.pop('delivery_scope', None)
        state_path.write_text(json.dumps(state),encoding='utf-8')
        self.task = o.read(self.root, '.ai/tasks/AUDIT-001.json')
        self.head = self.task['base_revision']

    def run_packet(self, task=None, provider='codex', **kw):
        (self.root/'.ai/tasks/test.json').write_text(json.dumps(task or self.task), encoding='utf-8')
        return o.packet('.ai/tasks/test.json', provider, root=self.root, head=self.head, **kw)

    def rejected(self, **changes):
        task = copy.deepcopy(self.task)
        task.update(changes)
        with self.assertRaises(ValueError):
            self.run_packet(task)

    def test_all_provider_packets_and_determinism(self):
        for provider in o.PROVIDERS:
            first = self.run_packet(provider=provider)
            self.assertEqual(first, self.run_packet(provider=provider))
            self.assertIn(provider, first['provider'])
            self.assertIn('BR-03', first['rule_ids'])

    def test_changed_context_changes_digest(self):
        original = self.run_packet()
        before = original['packet_sha256']
        self.assertTrue(o.verify(original, root=self.root, head=self.head))
        with (self.root/'AGENTS.md').open('a', encoding='utf-8') as f:
            f.write('\nChanged authority input\n')
        self.assertNotEqual(before, self.run_packet()['packet_sha256'])
        with self.assertRaises(ValueError):
            o.verify(original, root=self.root, head=self.head)

    def test_tampered_and_stale_packet(self):
        original = self.run_packet()
        with self.assertRaises(ValueError):
            o.verify(original, root=self.root, head='0'*40)
        original['write_paths'].append('shared/')
        with self.assertRaises(ValueError):
            o.verify(original, root=self.root, head=self.head)

    def test_missing_authorization(self):
        self.rejected(authorization_reference='')

    def test_stale_revision(self):
        self.rejected(base_revision='0'*40)

    def test_self_review(self):
        self.rejected(reviewer_role=self.task['owner_role'])

    def test_implementation_closed(self):
        self.rejected(kind='implementation')

    def test_unready_states(self):
        for status in ['proposed', 'blocked', 'closed']:
            self.rejected(status=status)

    def test_unknown_rules_and_roles(self):
        self.rejected(rule_ids=['BR-99'])
        self.rejected(owner_role='missing')

    def test_unsafe_or_baseline_or_app_paths(self):
        for path in ['../escape', 'C:/escape', '/escape', '.git/config', 'docs/',
                     'docs/design/', 'docs/product', 'shared/', '.ai/', '.ai//approvals/a.json',
                     '.ai/./state/project.json', '.ai/approvals/a.json', '.ai/state/project.json']:
            self.rejected(write_paths=[path])

    def test_dependency_requires_human_closure(self):
        dep = self.root/'.ai/tasks/dep.json'
        for content in [{'status': 'proposed'}, {'status': 'closed'}]:
            dep.write_text(json.dumps(content), encoding='utf-8')
            self.rejected(dependencies=['.ai/tasks/dep.json'])
        dep.write_text(json.dumps({'id': 'DEP', 'status': 'closed', 'human_decision_reference': 'human recorded evidence'}))
        task = copy.deepcopy(self.task)
        task['dependencies'] = ['.ai/tasks/dep.json']
        self.assertEqual(self.run_packet(task)['task'], 'AUDIT-001')

    def test_review_scope(self):
        task = copy.deepcopy(self.task)
        task['status'] = 'review_pending'
        result = self.run_packet(task, review=True)
        self.assertEqual(result['role'], task['reviewer_role'])
        self.assertEqual(result['write_paths'], [task['review_evidence_path']])
        with self.assertRaises(ValueError):
            self.run_packet(review=True)

    def test_duplicate_rule_owner_and_missing_profile(self):
        rulefile = self.root/'.ai/rules.json'
        data = json.loads(rulefile.read_text())
        data['rules'].append(data['rules'][0])
        rulefile.write_text(json.dumps(data))
        with self.assertRaises(ValueError):
            self.run_packet()
        data['rules'].pop()
        rulefile.write_text(json.dumps(data))
        (self.root/'.codex/agents/documentation-engineer.toml').unlink()
        with self.assertRaises(ValueError):
            self.run_packet()

    def test_strict_task_and_state_types(self):
        for field, value in [('acceptance', 'ok'), ('dependencies', {}), ('write_paths', 'docs/spec/'),
                             ('rule_ids', 'BR-01'), ('schemaVersion', True), ('owner_role', [])]:
            self.rejected(**{field: value})
        state_path = self.root/'.ai/state/project.json'
        original = json.loads(state_path.read_text())
        for value in ['false', 'true', 0, 1, None, [], {}]:
            state_path.write_text(json.dumps({**original, 'implementation_authorized': value}))
            self.rejected(kind='implementation')

    def test_protected_ancestor_case_and_portable_paths(self):
        for path in ['.ai/state', '.ai/state/', '.ai/State/', '.ai/approvals/', '.ai/',
                     'docs/', 'docs/Design/', '.ai/state /project.json', 'docs/spec/NUL.txt']:
            self.rejected(write_paths=[path])

    def test_review_requires_review_mode(self):
        self.rejected(reviewer_role='ios-engineer')

    def test_profile_drift_is_rejected(self):
        role = self.root/'.ai/roles/documentation-engineer.md'
        role.write_text(role.read_text()+'\nChanged canonical instructions\n')
        with self.assertRaises(ValueError):
            self.run_packet()

    def test_master_and_visual_asset_changes_invalidate_packet(self):
        for name in ['docs/product/ZeeFlow_Master_Product_Blueprint_v1.1.docx',
                     'docs/design/screens/S01.png']:
            result = self.run_packet()
            path = self.root/name
            original = path.read_bytes()
            path.write_bytes(original+b'changed')
            with self.assertRaises(ValueError):
                o.verify(result, root=self.root, head=self.head)
            with self.assertRaises(ValueError):
                self.run_packet()
            path.write_bytes(original)

    def test_recomputed_digest_cannot_replace_semantics(self):
        import hashlib
        result = self.run_packet()
        result['inputs_sha256'] = {}
        result['write_paths'] = ['.ai/state/project.json']
        unsigned = {k: v for k, v in result.items() if k != 'packet_sha256'}
        result['packet_sha256'] = hashlib.sha256(json.dumps(unsigned, sort_keys=True).encode()).hexdigest()
        with self.assertRaises(ValueError):
            o.verify(result, root=self.root, head=self.head)

    def test_dependency_cycle_rejected(self):
        dep = self.root/'.ai/tasks/dep.json'
        dep.write_text(json.dumps({'status': 'closed', 'human_decision_reference': 'human evidence',
                                   'dependencies': ['.ai/tasks/dep.json']}))
        self.rejected(dependencies=['.ai/tasks/dep.json'])

    def set_delivery_scope(self):
        state_path = self.root/'.ai/state/project.json'
        state = json.loads(state_path.read_text(encoding='utf-8'))
        state['delivery_scope'] = '.ai/state/test-scope.json'
        state_path.write_text(json.dumps(state), encoding='utf-8')
        (self.root/'docs/current.md').write_text('Current scope', encoding='utf-8')
        (self.root/state['delivery_scope']).write_text(json.dumps({
            'schemaVersion': 1,
            'id': 'CURRENT',
            'plan': 'docs/current.md',
            'deferred_tasks': ['PARKED-001'],
            'deferred_paths': ['docs/parked/', 'iosApp/Presentation/Business/'],
            'overrides': {'AUDIT-001': {'dependencies': [], 'routes': ['S01'],
                                        'acceptance': ['Direct booking only']}}
        }), encoding='utf-8')

    def test_parked_task_and_dependency_cannot_be_dispatched(self):
        closed = {'status': 'closed', 'human_decision_reference': 'historical acceptance'}
        canonical, lower = '.ai/tasks/PARKED-001.json', '.ai/tasks/parked-001.json'
        for path in (canonical, lower):
            (self.root/path).write_text(json.dumps({**closed, 'id': 'PARKED-001'}), encoding='utf-8')
        transit = '.ai/tasks/RETAINED-001.json'
        (self.root/transit).write_text(json.dumps({**closed, 'id': 'RETAINED-001',
                                                 'dependencies': [lower]}), encoding='utf-8')
        tasks = [{**self.task, 'dependencies': [path]} for path in (canonical, lower, transit)]
        saved = [self.run_packet(task) for task in tasks]
        self.set_delivery_scope()
        with self.assertRaisesRegex(ValueError, 'Task or dependency is parked'):
            self.run_packet({**self.task, 'id': 'PARKED-001', 'review_evidence_path': '.ai/evidence/PARKED-001/'})
        for task, packet in zip(tasks, saved):
            with self.subTest(dependencies=task['dependencies']):
                with self.assertRaisesRegex(ValueError, 'Task or dependency is parked'):
                    self.run_packet(task)
                with self.assertRaisesRegex(ValueError, 'Task or dependency is parked'):
                    o.verify(packet, root=self.root, head=self.head)

    def test_current_scope_requires_scoped_routes_and_excludes_parked_writes(self):
        self.set_delivery_scope()
        task = {**self.task, 'dependencies': [], 'delivery_scope': 'CURRENT',
                'routes': ['S01'], 'acceptance': ['Direct booking only']}
        packet = self.run_packet(task)
        self.assertIn('current delivery plan', packet['instruction'])
        with self.assertRaisesRegex(ValueError, 'Task must use the current delivery scope'):
            self.run_packet({**task, 'routes': ['S01', 'S14']})
        with self.assertRaisesRegex(ValueError, 'Task must use the current delivery scope'):
            self.run_packet({**task, 'acceptance': ['Inquiry-to-booking story']})
        with self.assertRaisesRegex(ValueError, 'Write path is parked'):
            self.run_packet({**task, 'write_paths': ['docs/PARKED/spec.md']})
        self.run_packet(task)
        (self.root/'docs/current.md').write_text('Changed delivery scope', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'Packet no longer matches'):
            o.verify(packet, root=self.root, head=self.head)

    def test_ancestor_scope_cannot_include_parked_work(self):
        self.set_delivery_scope()
        state_path = self.root/'.ai/state/project.json'
        state = json.loads(state_path.read_text(encoding='utf-8'))
        state_path.write_text(json.dumps({**state, 'implementation_authorized': True}), encoding='utf-8')
        task = {**self.task, 'id': 'APP-001', 'kind': 'implementation', 'owner_role': 'orchestrator',
                'review_evidence_path': '.ai/evidence/APP-001/'}
        with self.assertRaisesRegex(ValueError, 'Write path is parked'):
            self.run_packet({**task, 'write_paths': ['iosApp/', 'androidApp/']})
        self.assertEqual(self.run_packet({**task, 'write_paths': ['iosApp/Presentation/Shell/']})['task'], 'APP-001')


if __name__ == '__main__':
    unittest.main()
