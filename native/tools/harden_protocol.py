"""Bound allocations in the protocol compiler pinned in references.lock.json."""

from pathlib import Path
import sys

root = Path(sys.argv[1])


def patch(path, old, new):
    p = root / path
    text = p.read_text(encoding="utf-8")
    if new in text:
        return
    if text.count(old) != 1:
        raise SystemExit(f"Protocol source changed: {path}; review the patch")
    p.write_text(text.replace(old, new), encoding="utf-8")


patch(
    "include/bedrock/protocol/stream.hpp",
    "#include <string_view>",
    "#include <string_view>\n#include <stdexcept>",
)
patch(
    "include/bedrock/protocol/stream.hpp",
    "    explicit BinaryReader(std::string_view buf) : view_(buf) {}",
    """    explicit BinaryReader(std::string_view buf) : view_(buf) {}
    void inspectElements(std::uint64_t count) {
        if (count > inspection_budget_) throw std::length_error("protocol inspection budget");
        inspection_budget_ -= static_cast<std::size_t>(count);
    }
private:
    std::size_t inspection_budget_{8192};
public:""",
)
patch(
    "compiler/src/bedrock_protocol_compiler/cpp/field.py",
    "                $target$.reserve(detail::initialCapacity(static_cast<std::size_t>(*count$depth$)));",
    "                stream.inspectElements(static_cast<std::uint64_t>(*count$depth$));\n"
    "                $target$.reserve(detail::initialCapacity(static_cast<std::size_t>(*count$depth$)));",
)
patch(
    "compiler/src/bedrock_protocol_compiler/cpp/field.py",
    "                if (!count$depth$) $fail$\n                for (std::size_t i$depth$ = 0;",
    "                if (!count$depth$) $fail$\n"
    "                stream.inspectElements(static_cast<std::uint64_t>(*count$depth$));\n"
    "                for (std::size_t i$depth$ = 0;",
)
patch(
    "include/bedrock/protocol/nbt.hpp",
    "auto readTag(BinaryReader &stream, nbt::Type type, int depth) -> std::expected<Tag, Errc>\n{",
    "auto readTag(BinaryReader &stream, nbt::Type type, int depth) -> std::expected<Tag, Errc>\n{\n"
    "    stream.inspectElements(1);",
)
patch(
    "include/bedrock/protocol/datastore.hpp",
    "    static auto deserialize(BinaryReader &stream, int depth) -> std::expected<DynamicValue, Errc>\n    {",
    "    static auto deserialize(BinaryReader &stream, int depth) -> std::expected<DynamicValue, Errc>\n    {\n"
    "        stream.inspectElements(1);",
)
