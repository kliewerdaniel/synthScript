from enum import Enum


class NodeType(str, Enum):
    BOOK = "Book"
    BLOG = "Blog"
    REPOSITORY = "Repository"
    APPLICATION = "Application"
    SPECIFICATION = "Specification"
    REQUIREMENT = "Requirement"
    TASK = "Task"
    FEATURE = "Feature"
    BUG = "Bug"
    RESEARCH = "Research"
    CONCEPT = "Concept"
    PERSONA = "Persona"
    WORKSPACE = "Workspace"
    AGENT = "Agent"
    DOCUMENT = "Document"


class EdgeType(str, Enum):
    DEPENDS_ON = "depends_on"
    IMPLEMENTS = "implements"
    REFERENCES = "references"
    GENERATED_FROM = "generated_from"
    ASSIGNED_TO = "assigned_to"
    REVIEWED_BY = "reviewed_by"
    BLOCKS = "blocks"
    CONTAINS = "contains"
    EXTENDS = "extends"
    UPDATES = "updates"


class TaskType(str, Enum):
    FEATURE = "feature"
    BUGFIX = "bugfix"
    RESEARCH = "research"
    DOCUMENTATION = "documentation"
    REVIEW = "review"
    CHORE = "chore"


class TaskState(str, Enum):
    PENDING = "pending"
    ASSIGNED = "assigned"
    IN_PROGRESS = "in_progress"
    REVIEW = "review"
    CHANGES_REQUESTED = "changes_requested"
    APPROVED = "approved"
    REJECTED = "rejected"
    MERGED = "merged"
    PUBLISHED = "published"


class RequirementPriority(str, Enum):
    MUST = "must"
    SHOULD = "should"
    COULD = "could"
    WONT = "wont"


class RequirementCategory(str, Enum):
    FUNCTIONAL = "functional"
    NONFUNCTIONAL = "nonfunctional"
    PERFORMANCE = "performance"
    SECURITY = "security"


class RequirementStatus(str, Enum):
    PROPOSED = "proposed"
    ACCEPTED = "accepted"
    IMPLEMENTED = "implemented"
    DEPRECATED = "deprecated"


class SpecStatus(str, Enum):
    DRAFT = "draft"
    REVIEW = "review"
    APPROVED = "approved"
    PUBLISHED = "published"


class WorkspaceStatus(str, Enum):
    ACTIVE = "active"
    PAUSED = "paused"
    COMPLETED = "completed"
    ARCHIVED = "archived"


class AgentStatus(str, Enum):
    IDLE = "idle"
    BUSY = "busy"
    OFFLINE = "offline"
    ERROR = "error"


class DocStatus(str, Enum):
    DRAFT = "draft"
    REVIEW = "review"
    APPROVED = "approved"
    PUBLISHED = "published"
    ARCHIVED = "archived"


class ExecutionStrategy(str, Enum):
    SEQUENTIAL = "sequential"
    PARALLEL = "parallel"
    DEPENDENCY_GRAPH = "dependency-graph"


class PipelineState(str, Enum):
    IDLE = "idle"
    INGESTING = "ingesting"
    BUILDING_GRAPH = "building_graph"
    COMPILING = "compiling"
    GENERATING_PLANS = "generating_plans"
    BUILDING_EXECUTION_GRAPH = "building_execution_graph"
    EXECUTING = "executing"
    REVIEWING = "reviewing"
    MERGING = "merging"
    UPDATING_GRAPH = "updating_graph"
    COMPLETE = "complete"
    FAILED = "failed"
