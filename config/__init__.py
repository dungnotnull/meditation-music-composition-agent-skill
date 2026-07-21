#!/usr/bin/env python3
"""
Configuration Package - meditation-music-composition
======================================================

Type-safe configuration management for the meditation music composition
skill. Handles environment variables, LLM parameters, system-wide feature
flags, and runtime settings with validation and schema enforcement.

Usage:
    from config import get_config, get_sources, get_logging_config

    config = get_config()
    print(config.project.version)

    sources = get_sources()
    print(sources.academic.semantic_scholar.base_url)
"""

from __future__ import annotations

import copy
import logging
import os
import yaml
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

logger = logging.getLogger(__name__)

# Paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = PROJECT_ROOT / "config"
SETTINGS_PATH = CONFIG_DIR / "settings.yaml"
SOURCES_PATH = CONFIG_DIR / "sources.yaml"
LOGGING_PATH = CONFIG_DIR / "logging.yaml"
QUALITY_GATES_PATH = CONFIG_DIR / "quality_gates.yaml"
ENVIRONMENTS_DIR = CONFIG_DIR / "environments"

# Environment variable prefix
ENV_PREFIX = "MMC_"

# Current environment (default: production)
_CURRENT_ENVIRONMENT: str = os.getenv(f"{ENV_PREFIX}ENVIRONMENT", "production")


class ConfigError(Exception):
    """Configuration error exception."""

    pass


class ValidationError(ConfigError):
    """Configuration validation error exception."""

    pass


@dataclass
class ProjectConfig:
    """Project-level configuration."""

    name: str
    version: str
    domain: str
    description: str = ""

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ProjectConfig":
        """Create from dictionary."""
        return cls(
            name=data.get("name", ""),
            version=data.get("version", "0.0.0"),
            domain=data.get("domain", ""),
            description=data.get("description", "")
        )


@dataclass
class QualityGateConfig:
    """Quality gate configuration."""

    id: str
    name: str
    auto_fix: str
    enforcement: str
    retry_max: int = 2
    enabled: bool = True
    **kwargs: Any

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "QualityGateConfig":
        """Create from dictionary."""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            auto_fix=data.get("auto_fix", ""),
            enforcement=data.get("enforcement", ""),
            retry_max=data.get("retry_max", 2),
            enabled=data.get("enabled", True),
            **{k: v for k, v in data.items() if k not in ["id", "name", "auto_fix", "enforcement", "retry_max", "enabled"]}
        )


@dataclass
class AnalysisConfig:
    """Analysis-level configuration."""

    default_language: str = "en"
    supported_languages: List[str] = field(default_factory=lambda: ["en", "vi"])
    quality_gates: Dict[str, List[QualityGateConfig]] = field(default_factory=dict)
    degradation_levels: int = 5
    auto_retry: int = 2
    exit_on_failure: bool = False

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "AnalysisConfig":
        """Create from dictionary."""
        quality_gates = {}
        for category in ["universal", "domain"]:
            gates_data = data.get("quality_gates", {}).get(category, [])
            quality_gates[category] = [
                QualityGateConfig.from_dict(gate) if isinstance(gate, dict) else gate
                for gate in gates_data
            ]

        return cls(
            default_language=data.get("default_language", "en"),
            supported_languages=data.get("supported_languages", ["en", "vi"]),
            quality_gates=quality_gates,
            degradation_levels=data.get("degradation", {}).get("levels", 5),
            auto_retry=data.get("degradation", {}).get("auto_retry", 2),
            exit_on_failure=data.get("degradation", {}).get("exit_on_failure", False)
        )


@dataclass
class KnowledgeConfig:
    """Knowledge pipeline configuration."""

    base_path: str = "SECOND-KNOWLEDGE-BRAIN.md"
    update_schedule: str = "weekly"
    sources: List[str] = field(default_factory=list)
    dedup_method: str = "sha256"
    case_insensitive: bool = True
    recency_weight: float = 0.4
    relevance_weight: float = 0.4
    citation_weight: float = 0.2
    max_score: float = 10.0
    timeout: int = 30
    max_retries: int = 3
    batch_size: int = 50

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "KnowledgeConfig":
        """Create from dictionary."""
        dedup_config = data.get("dedup", {})
        scoring_config = data.get("scoring", {})
        crawl_config = data.get("crawl", {})

        return cls(
            base_path=data.get("base_path", "SECOND-KNOWLEDGE-BRAIN.md"),
            update_schedule=data.get("update_schedule", "weekly"),
            sources=data.get("sources", []),
            dedup_method=dedup_config.get("method", "sha256"),
            case_insensitive=dedup_config.get("case_insensitive", True),
            recency_weight=scoring_config.get("recency_weight", 0.4),
            relevance_weight=scoring_config.get("relevance_weight", 0.4),
            citation_weight=scoring_config.get("citation_weight", 0.2),
            max_score=scoring_config.get("max_score", 10.0),
            timeout=crawl_config.get("timeout", 30),
            max_retries=crawl_config.get("max_retries", 3),
            batch_size=crawl_config.get("batch_size", 50)
        )


@dataclass
class ValidationConfig:
    """Validation configuration."""

    strict_mode: bool = False
    fail_fast: bool = False
    warn_on_deprecated: bool = True
    schema_validation: bool = True

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ValidationConfig":
        """Create from dictionary."""
        return cls(
            strict_mode=data.get("strict_mode", False),
            fail_fast=data.get("fail_fast", False),
            warn_on_deprecated=data.get("warn_on_deprecated", True),
            schema_validation=data.get("schema_validation", True)
        )


@dataclass
class LoggingConfig:
    """Logging configuration."""

    level: str = "INFO"
    format: str = "standard"
    console: bool = True
    file: bool = True
    rotation: str = "10MB"
    retention: int = 5

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "LoggingConfig":
        """Create from dictionary."""
        return cls(
            level=data.get("level", "INFO"),
            format=data.get("format", "standard"),
            console=data.get("console", True),
            file=data.get("file", True),
            rotation=data.get("rotation", "10MB"),
            retention=data.get("retention", 5)
        )


@dataclass
class SourcesConfig:
    """Data sources configuration."""

    academic: Dict[str, Any] = field(default_factory=dict)
    professional: Dict[str, Any] = field(default_factory=dict)
    rss: Dict[str, Any] = field(default_factory=dict)
    fallback: Dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "SourcesConfig":
        """Create from dictionary."""
        sources = data.get("sources", {})
        return cls(
            academic=sources.get("academic", {}),
            professional=sources.get("professional", {}),
            rss=sources.get("rss", {}),
            fallback=sources.get("fallback", {})
        )


@dataclass
class Config:
    """Main configuration container."""

    project: ProjectConfig
    analysis: AnalysisConfig
    knowledge: KnowledgeConfig
    validation: ValidationConfig
    logging: LoggingConfig
    sources: Optional[SourcesConfig] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Config":
        """Create from dictionary."""
        return cls(
            project=ProjectConfig.from_dict(data.get("project", {})),
            analysis=AnalysisConfig.from_dict(data.get("analysis", {})),
            knowledge=KnowledgeConfig.from_dict(data.get("knowledge", {})),
            validation=ValidationConfig.from_dict(data.get("validation", {})),
            logging=LoggingConfig.from_dict(data.get("logging", {}))
        )

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "project": self.project.__dict__,
            "analysis": self.analysis.__dict__,
            "knowledge": self.knowledge.__dict__,
            "validation": self.validation.__dict__,
            "logging": self.logging.__dict__
        }


def load_yaml(path: Path) -> Dict[str, Any]:
    """
    Load a YAML file.

    Args:
        path: Path to YAML file

    Returns:
        Dictionary representation of YAML content

    Raises:
        ConfigError: If file cannot be loaded
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    except FileNotFoundError:
        logger.warning(f"Configuration file not found: {path}")
        return {}
    except yaml.YAMLError as e:
        raise ConfigError(f"Error loading YAML from {path}: {e}")


def apply_env_overrides(config_dict: Dict[str, Any]) -> Dict[str, Any]:
    """
    Apply environment variable overrides to configuration.

    Args:
        config_dict: Configuration dictionary to modify

    Returns:
        Modified configuration dictionary
    """
    # Map environment variables to configuration paths
    env_mappings = {
        f"{ENV_PREFIX}LOG_LEVEL": ("logging", "level"),
        f"{ENV_PREFIX}KNOWLEDGE_TIMEOUT": ("knowledge", "timeout"),
        f"{ENV_PREFIX}STRICT_MODE": ("validation", "strict_mode"),
        f"{ENV_PREFIX}ENVIRONMENT": ("_environment",),  # Special case
    }

    for env_var, config_path in env_mappings.items():
        value = os.getenv(env_var)
        if value is not None:
            # Navigate to the correct location in the dict
            current = config_dict
            for key in config_path[:-1]:
                if key not in current:
                    current[key] = {}
                current = current[key]

            # Apply type conversion
            final_key = config_path[-1]
            if final_key == "_environment":
                continue  # Handled separately
            elif value.lower() in ("true", "yes", "1"):
                value = True
            elif value.lower() in ("false", "no", "0"):
                value = False
            elif value.isdigit():
                value = int(value)

            current[final_key] = value
            logger.debug(f"Applied environment override: {env_var} -> {config_path}")

    return config_dict


def load_environment_config(environment: str) -> Dict[str, Any]:
    """
    Load environment-specific configuration overrides.

    Args:
        environment: Environment name (development, production, testing)

    Returns:
        Environment-specific configuration dictionary
    """
    env_path = ENVIRONMENTS_DIR / f"{environment}.yaml"

    if not env_path.exists():
        logger.warning(f"Environment configuration not found: {env_path}")
        return {}

    return load_yaml(env_path)


def deep_merge(base: Dict[str, Any], override: Dict[str, Any]) -> Dict[str, Any]:
    """
    Deep merge two dictionaries.

    Args:
        base: Base dictionary
        override: Override dictionary

    Returns:
        Merged dictionary
    """
    result = copy.deepcopy(base)

    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value

    return result


def validate_config(config: Config) -> None:
    """
    Validate configuration.

    Args:
        config: Configuration to validate

    Raises:
        ValidationError: If configuration is invalid
    """
    # Validate version format
    if not config.project.version:
        raise ValidationError("Project version is required")

    # Validate supported languages
    if config.analysis.default_language not in config.analysis.supported_languages:
        raise ValidationError(
            f"Default language '{config.analysis.default_language}' not in supported languages"
        )

    # Validate degradation levels
    if not (1 <= config.analysis.degradation_levels <= 5):
        raise ValidationError("Degradation levels must be between 1 and 5")

    # Validate scoring weights
    total_weight = (
        config.knowledge.recency_weight +
        config.knowledge.relevance_weight +
        config.knowledge.citation_weight
    )
    if abs(total_weight - 1.0) > 0.01:
        raise ValidationError(
            f"Scoring weights must sum to 1.0, got {total_weight}"
        )

    logger.info("Configuration validation passed")


def get_config(env: Optional[str] = None, reload: bool = False) -> Config:
    """
    Load and return the main configuration.

    Args:
        env: Environment name (default: from MMC_ENVIRONMENT or "production")
        reload: Force reload even if cached

    Returns:
        Configuration object

    Raises:
        ConfigError: If configuration cannot be loaded
    """
    global _config_cache

    if not reload and _config_cache is not None:
        return _config_cache

    # Determine environment
    environment = env or os.getenv(f"{ENV_PREFIX}ENVIRONMENT", "production")

    # Load base configuration
    config_dict = load_yaml(SETTINGS_PATH)

    # Load environment overrides
    env_config = load_environment_config(environment)

    # Merge configurations
    config_dict = deep_merge(config_dict, env_config)

    # Apply environment variable overrides
    config_dict = apply_env_overrides(config_dict)

    # Create configuration object
    config = Config.from_dict(config_dict)

    # Validate
    try:
        validate_config(config)
    except ValidationError as e:
        raise ConfigError(f"Configuration validation failed: {e}")

    _config_cache = config
    logger.info(f"Configuration loaded for environment: {environment}")

    return config


def get_sources(reload: bool = False) -> SourcesConfig:
    """
    Load and return the data sources configuration.

    Args:
        reload: Force reload even if cached

    Returns:
        Sources configuration object
    """
    global _sources_cache

    if not reload and _sources_cache is not None:
        return _sources_cache

    sources_dict = load_yaml(SOURCES_PATH)
    _sources_cache = SourcesConfig.from_dict(sources_dict)

    logger.info("Data sources configuration loaded")
    return _sources_cache


def get_logging_config(env: Optional[str] = None) -> Dict[str, Any]:
    """
    Load and return the logging configuration.

    Args:
        env: Environment name

    Returns:
        Logging configuration dictionary
    """
    logging_dict = load_yaml(LOGGING_PATH)

    # Load environment overrides if available
    if env:
        env_path = ENVIRONMENTS_DIR / f"{env}.yaml"
        if env_path.exists():
            env_config = load_yaml(env_path)
            if "logging" in env_config:
                logging_dict = deep_merge(logging_dict, env_config["logging"])

    return logging_dict


def get_quality_gates_config() -> Dict[str, Any]:
    """
    Load and return the quality gates configuration.

    Returns:
        Quality gates configuration dictionary
    """
    return load_yaml(QUALITY_GATES_PATH)


# Global cache
_config_cache: Optional[Config] = None
_sources_cache: Optional[SourcesConfig] = None


def reset_config_cache() -> None:
    """Reset configuration cache (useful for testing)."""
    global _config_cache, _sources_cache
    _config_cache = None
    _sources_cache = None


class override_config:
    """
    Context manager for temporarily overriding configuration values.

    Usage:
        with override_config({'analysis.degradation.levels': 3}):
            # Use overridden value
            pass
        # Original value restored
    """

    def __init__(self, overrides: Dict[str, Any]):
        """
        Initialize with override dictionary.

        Args:
            overrides: Dictionary of config_path -> value overrides
        """
        self.overrides = overrides
        self.original: Optional[Config] = None

    def __enter__(self) -> "Config":
        """Enter context, apply overrides."""
        global _config_cache

        # Save original
        self.original = _config_cache

        if _config_cache is not None:
            # Apply overrides to cached config
            config_dict = _config_cache.to_dict()

            for path, value in self.overrides.items():
                keys = path.split(".")
                current = config_dict

                for key in keys[:-1]:
                    if key not in current:
                        current[key] = {}
                    current = current[key]

                current[keys[-1]] = value

            _config_cache = Config.from_dict(config_dict)

        return _config_cache or get_config()

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        """Exit context, restore original."""
        global _config_cache
        _config_cache = self.original


if __name__ == "__main__":
    # Test configuration loading
    logging.basicConfig(level=logging.DEBUG)

    print("Loading configuration...")
    config = get_config()

    print(f"\nProject: {config.project.name} v{config.project.version}")
    print(f"Domain: {config.project.domain}")

    print(f"\nAnalysis config:")
    print(f"  Default language: {config.analysis.default_language}")
    print(f"  Degradation levels: {config.analysis.degradation_levels}")

    print(f"\nKnowledge config:")
    print(f"  Update schedule: {config.knowledge.update_schedule}")
    print(f"  Sources: {config.knowledge.sources}")

    print(f"\nLoading sources...")
    sources = get_sources()
    print(f"  Academic sources: {list(sources.academic.keys())}")
    print(f"  Professional sources: {list(sources.professional.keys())}")

    print("\n✓ Configuration loaded successfully")
