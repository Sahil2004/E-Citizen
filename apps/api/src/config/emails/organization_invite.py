class OrganizationInviteEmailConfig:
    def __init__(self, to_email: str, password: str, organization_name: str, invitation_link: str):
        self._to_email = to_email
        self.password = password
        self.organization_name = organization_name
        self.invitation_link = invitation_link
        self._subject = f"You're invited to join {self.organization_name} as admin"

        self._old_user_body = f"""
Hello,

You have been invited to join the organization '{self.organization_name}' as an admin.
Please click the link below to log in:
http://heyelix.com{self.invitation_link}

Best regards,
HeyElix Team
"""

        self._new_user_body = f"""
Hello,

You have been invited to join the organization '{self.organization_name}' as an admin.

Please click the link below to accept the invitation and set up your account with the following temporary password: {self.password}:

http://heyelix.com{self.invitation_link}

Best regards,
HeyElix Team
"""

    @property
    def to_email(self):
        return self._to_email

    @property
    def body(self):
        if self.password is None:
            return self._old_user_body
        else:
            return self._new_user_body

    @property
    def subject(self):
        return self._subject