# Attributes

This section contains information about Cypress attributes.

## General information { #common }

Each object in {{product-name}} has a set of **attributes** associated with it. The set of attributes can be thought of as a key-value dictionary that is both readable and modifiable. Arbitrary non-empty strings can serve as attribute names. Random non-empty strings can be attribute names. Arbitrary [YSON](../../../../../../reference/storage/yson.md) structures can be values.

There are two kinds of attributes: **[system](#system_attr)** attributes and **[user](#user_attr)** attributes.

The special path modifier `/@` and the `get`, `list`, `set`, and `remove` commands are used to access object attributes. In addition to accessing an attribute as a whole, you can address a part of it if the attribute value is a composite type.

For more information about path modifiers, see [YPath](../../../../../../reference/storage/ypath.md).

For the `get` and `list` commands, you can optionally specify a list of attributes that you need to return along with the objects found.

## System attributes { #system_attr }

Different types of objects have their own set of type-specific system attributes. For example, all objects have the `id` attribute, tables have the `compression_codec` and `compressed_data_size` attributes. For more information about the attributes inherent to all objects, see [Objects](../../../../../../concepts/storage/objects.md).

System attributes are either modifiable (can be changed by the user), such as `compression_codec`, or unmodifiable, such as `compressed_data_size`. If you try to set an unmodifiable attribute, the system will return an error. Attempting to remove a system attribute will also cause an error.

Some attributes are **inheritable**: these attributes can be set on directories (a.k.a. map nodes) where they are nullable, i.e. may lack (and, indeed, do lack by default) a value. If no value for an inheritable attribute is specified when creating a new object, that attribute gets the value of the closest ancestor node, or the default value if no ancestor up to the root has the attribute set.

{% note warning "Attention" %}

As follows from the above, attribute inheritance only works when creating new nodes. Setting an inheritable attribute on a directory has no effect on already existing nodes is the subtree. In order to apply the change recursively, one has to set the attribute on each node (of relevant type) in the subtree.

{% endnote %}

Different types of objects inherit different sets of attributes. The following attributes are inherited by **tables, files, and journals:**
  - `chunk_merger_mode`;
  - `compression_codec`;
  - `enable_striped_erasure`;
  - `erasure_codec`;
  - `hunk_media`;
  - `hunk_primary_medium`;
  - `media`;
  - `primary_medium`;
  - `replication_factor`;
  - `vital`.

In addition, the following attributes are inherited by **tables only:**
  - `atomicity`;
  - `hunk_erasure_codec`;
  - `commit_ordering`;
  - `in_memory_mode`;
  - `optimize_for`;
  - `profiling_mode`;
  - `profiling_tag`;
  - `tablet_cell_bundle`.

**Chaos replicated tables** inherit the following attributes:
  - `chaos_cell_bundle`.

System attributes can also be **opaque** (or **computed**). The value of an **opaque** attribute will be available only when explicitly requested with the `get` command, but will not be available when all attributes are requested. Specifically, when all attributes are requested, the value of an opaque attribute will be set to **entity**. Most often, attributes are declared as opaque when they have a large value (in terms of occupied memory) or take a long time to compute. In practical terms, if the value of an attribute is 100 KB or more, you should probably make it opaque. In this case, when all attributes are requested, it will not be returned, making it fast to read all attributes. To get the value of an opaque attribute, you must explicitly request it. An example of an opaque attribute will be a list of all table chunks (the `chunk_ids` attribute) or the total usage of resources by Cypress subtree (the `recursive_resource_usage` attribute).

Below is a list of attributes of {{product-name}} system objects:

- [Attributes of any object]({{ core-docs-root }}/{{ lang }}/concepts/storage/objects{{ docs-revision-query }}#attributes).
- [Attributes of Cypress nodes]({{ core-docs-root }}/{{ lang }}/concepts/storage/cypress{{ docs-revision-query }}#attributes).
- [Attributes of static tables]({{ core-docs-root }}/{{ lang }}/concepts/storage/static-tables{{ docs-revision-query }}#attributes).
- [Attributes of dynamic tables]({{ core-docs-root }}/{{ lang }}/concepts/dynamic-tables/overview{{ docs-revision-query }}#attributes).
- [Attributes of files]({{ core-docs-root }}/{{ lang }}/concepts/storage/files{{ docs-revision-query }}#attributes).
- The [compression_codec]({{ core-docs-root }}/{{ lang }}/reference/storage/compression{{ docs-revision-query }}#get_compression) and [erasure_codec]({{ core-docs-root }}/{{ lang }}/reference/storage/replication{{ docs-revision-query }}#erasure) attributes for tables and files.
- [Attributes of transactions]({{ core-docs-root }}/{{ lang }}/concepts/storage/transactions{{ docs-revision-query }}#attributes).
- [Attributes of links]({{ core-docs-root }}/{{ lang }}/concepts/storage/links{{ docs-revision-query }}#attributes).
- [Attributes of accounts]({{ core-docs-root }}/{{ lang }}/reference/storage/accounts{{ docs-revision-query }}#account_attributes).
- [Attributes of media]({{ core-docs-root }}/{{ lang }}/reference/storage/media{{ docs-revision-query }}#attributes).

## User attributes { #user_attr }

The user can set user-defined attributes.

{% note warning "Attention" %}

The names (keys) of user attributes must not coincide with the names of system attributes. We recommend starting user attribute names with an underscore to avoid potential problems in the future if the set of system attributes is extended.

{% endnote %}

{% note warning "Attention" %}

Attributes are metadata that is being stored in the Cypress master server memory. It is recommended that the total volume of all user attributes does not exceed hundreds of megabytes.

{% endnote %}

## How attributes are stored in the system { #how_stored }

System attributes can be stored in various ways, depending on the object type. Some attributes are computed on the fly instead of being stored. All user attributes are stored as a single key-value dict. This dictionary is encoded as YSON, so accessing the value of a specific attribute requires YSON-decoding.

```bash
yt set //tmp/@my_attribute '{x=10; y=["hello"; "world"]}'
yt get //tmp/@my_attribute/x
10
yt get //tmp/@my_attribute/y/1
"world"

yt set //tmp/@my_attribute/y/@inner_attribute attr
yt get //tmp/@my_attribute/y/@inner_attribute
"attr"
```

## Examples { #examples }

```bash
# Getting all object attributes
yt get //tmp/@
{
  "creation_time" = "2013-12-06T19:00:48.256444Z";
  "locks" = [];
 ...
}

# Getting a specific object attribute
yt get //tmp/@type
"map_node"

# Setting a specific object attribute
yt set //tmp/@my_attribute "my_value"

# Removing an attribute
yt remove //tmp/@my_attribute

# creating a table
echo '{"a": 10, "b": "hello"}' | yt write //tmp/my_table --format json

# Getting the first table chunk
yt get //tmp/my_table/@chunk_ids/0
"3ab1-cd56f-3ec0064-c8998820"

# Removing a table
yt remove //tmp/my_table --force


# Requesting a list with attributes
yt list / --attribute type --format '<format=pretty>yson'
[
    <
        "type" = "map_node"
    > "home";
    <
        "type" = "map_node"
    > "kiwi";
   ....
]
```

## Attributes on paths { #path_attr }

A popular scenario for using attributes is annotating the path to tables and files when making requests. For more information, see [Operation options](../../../../../../reference/data-processing/operations/operations-options.md#path_attributes) and [YPath](../../../../../../reference/storage/ypath.md#known_attributes).
