from app.models.canonical import CanonicalRoom
from app.models.matched_room import MatchedRoom
from app.rules.rules_engine import check_area_mismatch, check_missing_from_ifc


def test_area_mismatch_fail():
    room1 = CanonicalRoom(match_key="living room", name="Living Room", source="spreadsheet", area = 20)
    room2 = CanonicalRoom(match_key="living room", name="Living Room", source="rhino", area = 5)
    matched = MatchedRoom(name="Living Room", canonical_rooms=[room1, room2])

    result = check_area_mismatch(matched)
    assert result.status == "fail"


def test_area_mismatch_pass():
    room1 = CanonicalRoom(match_key="living room", name="Living Room", source="spreadsheet", area = 20)
    room2 = CanonicalRoom(match_key="living room", name="Living Room", source="rhino", area = 22)
    matched = MatchedRoom(name="Living Room", canonical_rooms=[room1, room2])

    result = check_area_mismatch(matched)
    assert result.status == "pass"



def test_area_mismatch_warning():
    room1 = CanonicalRoom(match_key="living room", name="Living Room", source="spreadsheet", area = 12)
    room2 = CanonicalRoom(match_key="living room", name="Living Room", source="rhino", area = None )
    matched = MatchedRoom(name="Living Room", canonical_rooms=[room1, room2])

    result = check_area_mismatch(matched)
    assert result.status == "warning"




def test_missing_from_ifc_fail():
    room1 = CanonicalRoom(match_key="living room", name="Living Room", source="spreadsheet", area = 12)
    room2 = CanonicalRoom(match_key="living room", name="Living Room", source="rhino", area = 12)
    matched = MatchedRoom(name="Living Room", canonical_rooms=[room1, room2])

    result = check_missing_from_ifc(matched)
    assert result.status == "fail"



def test_missing_from_ifc_pass():
    room1 = CanonicalRoom(match_key="living room", name="Living Room", source="ifc", area = 12)
    room2 = CanonicalRoom(match_key="living room", name="Living Room", source="rhino", area = 12)
    matched = MatchedRoom(name="Living Room", canonical_rooms=[room1, room2])

    result = check_missing_from_ifc(matched)
    assert result.status == "pass"