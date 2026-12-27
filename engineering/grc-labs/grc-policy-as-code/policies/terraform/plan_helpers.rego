package compliance.plan_helpers

import rego.v1

configuration_root := object.get(
	object.get(input, "configuration", {}),
	"root_module",
	null,
)

planned_root := object.get(
	object.get(input, "planned_values", {}),
	"root_module",
	null,
)

resource_nodes(root) := [resource |
	[path, resource] := walk(root)
	count(path) >= 2
	path[count(path) - 2] == "resources"
	is_number(path[count(path) - 1])
]

invalid_resource_container(root) if {
	[path, value] := walk(root)
	count(path) >= 1
	path[count(path) - 1] == "resources"
	not is_array(value)
}

resource_schema_valid(resource) if {
	is_object(resource)
	resource.mode in {"managed", "data"}
	is_string(resource.address)
	resource.address != ""
	is_string(resource.type)
	resource.type != ""
	is_string(resource.name)
	resource.name != ""
}

module_tree_valid(root) if {
	is_object(root)
	not invalid_resource_container(root)
	every resource in resource_nodes(root) {
		resource_schema_valid(resource)
	}
}

valid_input if {
	module_tree_valid(configuration_root)
	module_tree_valid(planned_root)
}

# The configuration names a resource relative to its module, but the plan uses the full address.
# Without the module path, a bucket in a module would be judged by a bucket of the same name in the root module.
module_prefix(path) := concat("", [sprintf("module.%s.", [path[i + 1]]) |
	some i in numbers.range(0, count(path) - 3)
	i % 3 == 0
	path[i] == "module_calls"
])

configuration_resources := [object.union(resource, {
	"address": concat("", [prefix, resource.address]),
	"module_prefix": prefix,
}) |
	[path, resource] := walk(configuration_root)
	count(path) >= 2
	path[count(path) - 2] == "resources"
	is_number(path[count(path) - 1])
	resource.mode == "managed"
	prefix := module_prefix(path)
]

planned_resources := [resource |
	some resource in resource_nodes(planned_root)
	resource.mode == "managed"
]

resource_address(resource) := resource.address

references_resource(resource, address) if {
	references := object.get(
		object.get(object.get(resource, "expressions", {}), "bucket", {}),
		"references",
		[],
	)
	some reference in references
	concat("", [resource.module_prefix, reference]) == address
}

references_resource(resource, address) if {
	references := object.get(
		object.get(object.get(resource, "expressions", {}), "bucket", {}),
		"references",
		[],
	)
	some reference in references
	startswith(concat("", [resource.module_prefix, reference]), sprintf("%s.", [address]))
}

planned_resource(address) := resource if {
	some resource in planned_resources
	resource.address == address
}
