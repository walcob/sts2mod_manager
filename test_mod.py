import pytest
import json
import mod


@pytest.fixture
def mock_mod():
    return {
        "id": "MockMod",
        "name": "MockMod",
        "author": "Some Guy",
        "description": "A Mock Mod",
        "version": "v1.0.0",
        "has_pck": True,
        "has_dll": True,
        "dependencies": [],
        "affects_gameplay": False,
    }


@pytest.fixture
def create_tmp_mod_json(tmp_path, mock_mod):
    def _create_tmp_mod_json(mod={}):
        new_mod_obj = mock_mod
        new_mod_obj.update(mod)
        modDir = tmp_path / new_mod_obj["name"]
        modDir.mkdir()
        jsonFile = modDir / f"{new_mod_obj['name']}.json"
        with open(jsonFile, "w+") as file:
            json.dump(new_mod_obj, file)
        return jsonFile

    return _create_tmp_mod_json


def test_mod_init(create_tmp_mod_json, mock_mod):
    jsonFile = create_tmp_mod_json()
    new_mod = mod.Mod(jsonFile)
    for key in mock_mod:
        assert getattr(new_mod, key) == mock_mod[key]
