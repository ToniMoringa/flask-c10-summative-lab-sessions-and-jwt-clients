from marshmallow import Schema, fields, validate, ValidationError

class UserSignupSchema(Schema):
    username = fields.String(required=True, validate=validate.Length(min=3, max=80))
    password = fields.String(required=True, validate=validate.Length(min=6))
    gender_preference = fields.String(validate=validate.OneOf([
        'fem', 'masc', 'non-binary', 'prefer-not-to-say'
    ]))

class UserLoginSchema(Schema):
    username = fields.String(required=True)
    password = fields.String(required=True)

class WorkoutSchema(Schema):
    title = fields.String(required=True, validate=validate.Length(min=1, max=100))
    description = fields.String(validate=validate.Length(max=500))
    category = fields.String(required=True, validate=validate.Length(min=1, max=50))
    target_gender = fields.String(required=True, validate=validate.OneOf(['fem', 'masc', 'unisex']))
    duration_minutes = fields.Integer(required=True, validate=validate.Range(min=1))