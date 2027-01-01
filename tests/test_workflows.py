import copy, json, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from validate_workflows import validate, workflow_files  # noqa: E402

WORKFLOWS = sorted((ROOT / "workflows").glob("*.json"))


def validate_dict(wf: dict) -> list[str]:
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "wf.json"
        p.write_text(json.dumps(wf))
        return validate(p)


def base_workflow() -> dict:
    return json.loads(WORKFLOWS[0].read_text())


class TestLibrary(unittest.TestCase):
    def test_at_least_eight_workflows(self):
        self.assertGreaterEqual(len(WORKFLOWS), 8)

    def test_each_workflow_valid(self):
        for f in WORKFLOWS:
            with self.subTest(workflow=f.name):
                self.assertEqual(validate(f), [])

    def test_discovery_includes_numbered_root_workflows(self):
        # In the published repo the numbered workflows live at the root;
        # discovery must pick them up so CI validates them too.
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "workflows").mkdir()
            (root / "workflows" / "a.json").write_text("{}")
            (root / "00-error-workflow.json").write_text("{}")
            (root / "notes.json").write_text("{}")
            found = [p.name for p in workflow_files(root)]
            self.assertEqual(found, ["a.json", "00-error-workflow.json"])

    def test_each_has_doc_and_sample(self):
        for f in WORKFLOWS:
            with self.subTest(workflow=f.name):
                self.assertTrue((ROOT / "docs" / f"{f.stem}.md").exists())
                sample = json.loads((ROOT / "samples" / f"{f.stem}.json").read_text())
                self.assertIsInstance(sample, dict)

    def test_no_real_looking_urls(self):
        for f in WORKFLOWS:
            text = f.read_text()
            with self.subTest(workflow=f.name):
                self.assertNotIn("hooks.slack.com/services/T", text)
                self.assertTrue("example.com" in text or "REPLACE" in text
                                or "facebook.com" in text or "googleapis.com" in text)

    def test_error_handler_uses_error_trigger(self):
        wf = json.loads((ROOT / "workflows/global-error-handler.json").read_text())
        self.assertEqual(wf["nodes"][0]["type"], "n8n-nodes-base.errorTrigger")


class TestValidatorGuardrails(unittest.TestCase):
    def test_validator_catches_broken_connection(self):
        wf = base_workflow()
        wf["connections"]["Ghost"] = {"main": [[{"node": "Nowhere", "type": "main", "index": 0}]]}
        self.assertTrue(validate_dict(wf))

    def test_validator_catches_real_credential_id(self):
        wf = base_workflow()
        wf["nodes"][1]["credentials"] = {"httpHeaderAuth": {"id": "a1b2c3realid", "name": "y"}}
        self.assertTrue(any("placeholder" in e for e in validate_dict(wf)))

    def test_placeholder_credential_id_is_allowed(self):
        wf = base_workflow()
        wf["nodes"][1]["credentials"] = {
            "slackApi": {"id": "REPLACE_WITH_SLACK_CREDENTIAL_ID", "name": "Slack Bot"}}
        self.assertEqual(validate_dict(wf), [])

    def test_langchain_node_type_is_allowed(self):
        wf = base_workflow()
        wf["nodes"][1]["type"] = "@n8n/n8n-nodes-langchain.openAi"
        self.assertEqual(validate_dict(wf), [])

    def test_unknown_node_type_is_rejected(self):
        wf = base_workflow()
        wf["nodes"][1]["type"] = "some.random.node"
        self.assertTrue(any("unexpected type" in e for e in validate_dict(wf)))

    def test_second_trigger_need_not_be_connected(self):
        # e.g. receipt workflow has both Drive and Gmail triggers
        wf = base_workflow()
        extra = copy.deepcopy(wf["nodes"][0])
        extra["name"] = "Second Trigger"
        extra["type"] = "n8n-nodes-base.gmailTrigger"
        wf["nodes"].append(extra)
        self.assertEqual(validate_dict(wf), [])

    def test_disconnected_action_node_is_rejected(self):
        wf = base_workflow()
        orphan = copy.deepcopy(wf["nodes"][-1])
        orphan["name"] = "Orphan Action"
        wf["nodes"].append(orphan)
        self.assertTrue(any("not connected" in e for e in validate_dict(wf)))

    def test_duplicate_node_names_rejected(self):
        wf = base_workflow()
        wf["nodes"][1]["name"] = wf["nodes"][0]["name"]
        self.assertTrue(any("duplicate" in e for e in validate_dict(wf)))

    def test_secret_looking_string_rejected(self):
        wf = base_workflow()
        wf["nodes"][1]["parameters"] = {"note": "sk-" + "a" * 24}
        self.assertTrue(any("possible secret" in e for e in validate_dict(wf)))

    def test_invalid_json_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "broken.json"
            p.write_text("{not json")
            self.assertTrue(any("invalid JSON" in e for e in validate(p)))


if __name__ == "__main__":
    unittest.main()
