from marshmallow import Schema, fields, validate, ValidationError

class UserSignupSchema(Schema):
    """Validates signup input."""
    username = fields.String(required=True, validate=validate.Length(min=3, max=80))
    password = fields.String(required=True, validate=validate.Length(min=6))
    gender_preference = fields.String(validate=validate.OneOf([
        'fem', 'masc', 'non-binary', 'prefer-not-to-say'
    ]))

class UserLoginSchema(Schema):
    """Validates login input."""
    username = fields.String(required=True)
    password = fields.String(required=True)