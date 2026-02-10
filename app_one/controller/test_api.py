

from odoo import http
from odoo.http import Response
import json

class TestApi(http.Controller):

    @http.route("/api/test", methods=["GET"], auth="none", type="http", csrf=False)
    def test_end_point(self):
        print("inside api")


