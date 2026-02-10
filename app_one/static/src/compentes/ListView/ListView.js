/** @odoo-module **/
import { registry } from "@web/core/registry";
import { Component } from "@odoo/owl";

export class PropertyListView extends Component {
 static template="app_one.ListView";

}

registry.category("actions").add("app_one.action_ListView", PropertyListView);