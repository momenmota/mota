from core.models.organization import Organization
from core.enums.organization_type import OrganizationType


def test_create_organization():

    org = Organization(
        name="شركة الشرق",
        organization_type=OrganizationType.COMPANY
    )

    assert org.name == "شركة الشرق"