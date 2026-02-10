{
    'name' : 'App One' ,
    'author' :'Hossam Elguoshy',
    'action' : False,
    'category': '',
    'version' :'17.0.0.1.0',
    'depends' : ['base','sale_management','account','mail','contacts'
                 ],
    'data': [
                'security/security.xml',
                'security/ir.model.access.csv',

                'data/sequence.xml',
                'views/base_menu.xml',
                'views/property_view.xml',

               'views/owner_view.xml',
               'views/tag_view.xml',
               'views/sale_order_view.xml',
               'views/res_partner_view.xml',
               'views/property_history.xml',
               'wizard/change_state_wizard_view.xml',
               'reports/property_report.xml',
               'reports/invioce.xml',
               'views/invioce_inhert.xml',

            ],
    'assets':{
        'web.assets_backend':['app_one/static/src/css/property.css',
                             "app_one/static/src/compentes/ListView/ListView.css",
                             "app_one/static/src/compentes/ListView/ListView.js",
                             "app_one/static/src/compentes/ListView/ListView.xml",]
    },

    'application':True,

}