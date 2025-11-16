from odoo import models, fields, api


class Ingredients(models.Model):
    _name = 'recipe-base.ingredients'
    _description = 'Ingredients Model'

    name = fields.Char(
        string='Ingredient Name',
        required=True,
    )
    code = fields.Char(
        string='Ingredient Code',
    )
    category = fields.Selection(
        string='Category',
        selection=[
            ('vegetable', 'Vegetable'),
            ('fruit', 'Fruit'),
            ('dairy', 'Dairy'),
            ('meat', 'Meat'),
            ('grain', 'Grain'),
            ('spice', 'Spice'),
        ],
        required=True,
    )
    subcategory = fields.Char(
        string='Subcategory',
    )
    unit_of_measure = fields.Selection(
        string='Unit of Measure',
        selection=[
            ('kg', 'Kilogram'),
            ('g', 'Gram'),
            ('l', 'Liter'),
            ('ml', 'Milliliter'),
            ('pcs', 'Pieces'),
        ],
        required=True,
    )
    allergens = fields.Text(
        string='Allergens',
    )
    description = fields.Text(
        string='Description',
    )
    image = fields.Binary(
        string='Image',
    )
    seasonality = fields.Selection(
        string='Seasonality',
        selection=[
            ('spring', 'Spring'),
            ('summer', 'Summer'),
            ('autumn', 'Autumn'),
            ('winter', 'Winter'),
            ('all_year', 'All Year'),
        ],
    )


