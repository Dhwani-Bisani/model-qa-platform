from app.models.matched_room import MatchedRoom
from app.models.validation_result import ValidationResult


def check_area_mismatch(matched_room: MatchedRoom) -> ValidationResult:
    TOLERANCE = 10.0
    areas = [r.area for r in matched_room.canonical_rooms if r.area is not None]

    if len(areas) < 2:
        return ValidationResult(
            status = "warning",
            room_name = matched_room.name,
            rule_name = "area_mismatch",
            message = "fewer than 2 sources have area data, cannot compare"
        )
    diff_percent = (max(areas) - min(areas)) / max(areas) * 100
    if diff_percent > TOLERANCE:
        return ValidationResult(
            status = "fail",
            room_name = matched_room.name,
            rule_name = "area_mismatch",
            message = f"area differs by {diff_percent:.1f}% across sources"
        )
    else:
        return ValidationResult(
            status = "pass",
            room_name = matched_room.name,
            rule_name = "area_mismatch",
            message = "area consistent across sources"
        )
    



def check_missing_from_ifc(matched_room: MatchedRoom) -> ValidationResult:
    sources = [r.source for r in matched_room.canonical_rooms]
    if "ifc" in sources:
        return ValidationResult(
            status = "pass",
            room_name = matched_room.name,
            rule_name = "missing_from_ifc",
            message = "room present in ifc"
            )
    else:
        return ValidationResult(
            status = "fail",
            room_name = matched_room.name,
            rule_name = "missing_from_ifc",
            message = "room missing from ifc"
        )




def check_missing_from_rhino(matched_room: MatchedRoom) -> ValidationResult:
    sources = [r.source for r in matched_room.canonical_rooms]
    if "rhino" in sources:
        return ValidationResult(
            status = "pass",
            room_name = matched_room.name,
            rule_name = "missing_from_rhino",
            message = "room present in rhino"
            )
    else:
        return ValidationResult(
            status = "warning",
            room_name = matched_room.name,
            rule_name = "missing_from_rhino",
            message = "room missing from rhino"
        )




def check_orphan_in_brief(matched_room: MatchedRoom) -> ValidationResult:
    sources = [r.source for r in matched_room.canonical_rooms]
    if sources == ["spreadsheet"]:
        return ValidationResult(
            status = "warning",
            room_name = matched_room.name,
            rule_name = "orphan_in_brief",
            message = "room exists only in brief, not found in other sources"
            )
    else:
        return ValidationResult(
            status = "pass",
            room_name = matched_room.name,
            rule_name = "orphan_in_brief",
            message = "room matched across multiple sources"
        )




def check_level_mismatch(matched_room: MatchedRoom) -> ValidationResult:
    levels = [r.level for r in matched_room.canonical_rooms if r.level is not None]
    if len(set(levels)) > 1:
        return ValidationResult(
            status = "warning",
            room_name = matched_room.name,
            rule_name = "level_mismatch",
            message = "level differ across sources"
        )
    else:
        return ValidationResult(
                status = "pass",
                room_name = matched_room.name,
                rule_name = "level_mismatch",
                message = "level consistent across sources"
        )




def check_name_case_mismatch(matched_room: MatchedRoom) -> ValidationResult:
    names = [r.name for r in matched_room.canonical_rooms]
    if len(set(names)) > 1:
        return ValidationResult(
            status = "warning",
            room_name = matched_room.name,
            rule_name = "name_casing_mismatch",
            message = "name differ across sources"
        )
    else:
        return ValidationResult(
                status = "pass",
                room_name = matched_room.name,
                rule_name = "name_casing_mismatch",
                message = "name consistent across sources"
        )




def run_all_rules(matched_room: MatchedRoom) -> list[ValidationResult]:
    return [
        check_area_mismatch(matched_room),
        check_missing_from_ifc(matched_room),
        check_missing_from_rhino(matched_room),
        check_orphan_in_brief(matched_room),
        check_level_mismatch(matched_room),
        check_name_case_mismatch(matched_room)
    ]