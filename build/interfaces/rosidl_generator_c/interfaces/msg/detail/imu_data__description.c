// generated from rosidl_generator_c/resource/idl__description.c.em
// with input from interfaces:msg/ImuData.idl
// generated code does not contain a copyright notice

#include "interfaces/msg/detail/imu_data__functions.h"

ROSIDL_GENERATOR_C_PUBLIC_interfaces
const rosidl_type_hash_t *
interfaces__msg__ImuData__get_type_hash(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_type_hash_t hash = {1, {
      0xe5, 0x3c, 0x9e, 0x35, 0x3e, 0x80, 0x42, 0xe1,
      0x01, 0x3a, 0x49, 0xec, 0xea, 0xca, 0x70, 0x24,
      0x06, 0x90, 0x1b, 0x7f, 0x4f, 0xca, 0xe0, 0x00,
      0xe7, 0x39, 0x41, 0x8f, 0xb8, 0xa9, 0x27, 0xf4,
    }};
  return &hash;
}

#include <assert.h>
#include <string.h>

// Include directives for referenced types

// Hashes for external referenced types
#ifndef NDEBUG
#endif

static char interfaces__msg__ImuData__TYPE_NAME[] = "interfaces/msg/ImuData";

// Define type names, field names, and default values
static char interfaces__msg__ImuData__FIELD_NAME__roll[] = "roll";
static char interfaces__msg__ImuData__FIELD_NAME__pitch[] = "pitch";
static char interfaces__msg__ImuData__FIELD_NAME__yaw[] = "yaw";

static rosidl_runtime_c__type_description__Field interfaces__msg__ImuData__FIELDS[] = {
  {
    {interfaces__msg__ImuData__FIELD_NAME__roll, 4, 4},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {interfaces__msg__ImuData__FIELD_NAME__pitch, 5, 5},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {interfaces__msg__ImuData__FIELD_NAME__yaw, 3, 3},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
};

const rosidl_runtime_c__type_description__TypeDescription *
interfaces__msg__ImuData__get_type_description(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static bool constructed = false;
  static const rosidl_runtime_c__type_description__TypeDescription description = {
    {
      {interfaces__msg__ImuData__TYPE_NAME, 22, 22},
      {interfaces__msg__ImuData__FIELDS, 3, 3},
    },
    {NULL, 0, 0},
  };
  if (!constructed) {
    constructed = true;
  }
  return &description;
}

static char toplevel_type_raw_source[] =
  "float32 roll\n"
  "float32 pitch\n"
  "float32 yaw";

static char msg_encoding[] = "msg";

// Define all individual source functions

const rosidl_runtime_c__type_description__TypeSource *
interfaces__msg__ImuData__get_individual_type_description_source(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static const rosidl_runtime_c__type_description__TypeSource source = {
    {interfaces__msg__ImuData__TYPE_NAME, 22, 22},
    {msg_encoding, 3, 3},
    {toplevel_type_raw_source, 38, 38},
  };
  return &source;
}

const rosidl_runtime_c__type_description__TypeSource__Sequence *
interfaces__msg__ImuData__get_type_description_sources(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_runtime_c__type_description__TypeSource sources[1];
  static const rosidl_runtime_c__type_description__TypeSource__Sequence source_sequence = {sources, 1, 1};
  static bool constructed = false;
  if (!constructed) {
    sources[0] = *interfaces__msg__ImuData__get_individual_type_description_source(NULL),
    constructed = true;
  }
  return &source_sequence;
}
