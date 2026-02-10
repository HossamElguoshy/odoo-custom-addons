import requests

from odoo import http
from odoo.http import Response, request
import json

class PropertyApi(http.Controller):

    @http.route("/v1/property", methods=["POST"], auth="none", type="http", csrf=False)
    def post_property(self):
        args=request.httprequest.data.decode()
        vals=json.loads(args)

        if  not vals.get("name") :
            return request.make_json_response(
                {" message": "name not found"}, status=400
            )

        try:
            rec=request.env['property'].sudo().create(vals)

            if rec:
                return request.make_json_response(
                    { " message":"the field created",
                            "id":rec.id,
                            "name": rec.name,
                          },status=201
                )
        except Exception as error:
            return request.make_json_response(
                {" message": error }, status=400
            )






    @http.route("/v1/property/json", methods=["POST"], auth="none", type="json", csrf=False)
    def post_property_json(self):
        args = request.httprequest.data.decode()
        vals = json.loads(args)
        rec = request.env['property'].sudo().create(vals)
        print(rec)
        if rec:
            return {
                "message":"field created succeed"
            }

    @http.route("/v1/property/<int:property_id>",methods=["PUT"] , type="http",auth="none", csrf=False)
    def put_property(self,property_id):
        try:
            rec=request.env['property'].sudo().browse(property_id)
            if not rec:
                return request.make_json_response({
                    'message': 'the id of property not found'
                }, status=400)
            args = request.httprequest.data.decode()
            vals = json.loads(args)
            rec.write(vals)
            return request.make_json_response({
                "message":'update success',
                'id':rec.id,
                'name':rec.name
            },status=200)
        except Exception as error:
            return request.make_json_response({
                'message': error
            },status=400)

    @http.route("/v1/property/<int:property_id>", methods=["GET"], type="http", auth="none", csrf=False)
    def get_property(self, property_id):
        try:
            rec = request.env['property'].sudo().browse(property_id)
            if not rec.exists():
                return request.make_json_response({
                    'Error': 'the id of property not found'
                }, status=400)

            return request.make_json_response({

                'id': rec.id,
                'name': rec.name,
                'description':rec.description,
                'postcode':rec.postcode,
                'bedrooms':rec.bedrooms,
                'garage':rec.garage,
            }, status=200)
        except Exception as error:
            return request.make_json_response({
                'Error': error
            }, status=400)

    @http.route("/v1/property/<int:property_id>", methods=["DELETE"], type="http", auth="none", csrf=False)
    def delete_property(self, property_id):
        try:
            rec = request.env['property'].sudo().browse(property_id)
            if not rec.exists():
                return request.make_json_response({
                    'message': 'the id of property not found'
                }, status=400)

            rec.unlink()
            return request.make_json_response({
                "message": 'delete success',

            }, status=200)
        except Exception as error:
            return request.make_json_response({
                'message': error
            }, status=400)

    @http.route("/v1/properties", methods=["GET"], type="http", auth="none", csrf=False)
    def get_property_all(self):
        try:
            records = request.env['property'].sudo().search([])
            if not records:
                return request.make_json_response({
                    'Error': 'the records of property not found'
                }, status=400)

            return request.make_json_response([{

                'id': rec.id,
                'name': rec.name,
                'description': rec.description,
                'postcode': rec.postcode,
                'bedrooms': rec.bedrooms,
                'garage': rec.garage,
            } for rec in records ], status=200)
        except Exception as error:
            return request.make_json_response({
                'Error': error
            }, status=400)