# from odoo import http


# class Recipe-base(http.Controller):
#     @http.route('/recipe-base/recipe-base', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/recipe-base/recipe-base/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('recipe-base.listing', {
#             'root': '/recipe-base/recipe-base',
#             'objects': http.request.env['recipe-base.recipe-base'].search([]),
#         })

#     @http.route('/recipe-base/recipe-base/objects/<model("recipe-base.recipe-base"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('recipe-base.object', {
#             'object': obj
#         })

