{
    'name' : 'ToDo Management' ,
    'author' :'Hossam Elguoshy',
    'category': '',
    'version' :'17.0.0.1.0',
    'depends' : ['base'
                 ],
    'data': [
                'security/security.xml',
                'security/ir.model.access.csv',

                'views/todo_task_view.xml',
                'reports/todo_task_report.xml',
                'data/sequence.xml',
                 'wizard/assign_wizard_view.xml',
                 'wizard/archived_wizard_view.xml',
                'views/means.xml',


             ],
    'assets':{

    },

    'application':True,

}