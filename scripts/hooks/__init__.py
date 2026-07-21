#!/usr/bin/env python3
"""
Hooks System - meditation-music-composition
================================================

A comprehensive hooks and lifecycle management system for the meditation
music composition harness. Provides event emission, state synchronization,
and extensible hook points throughout the execution flow.

Hooks Types:
- pre-analysis: Before analysis begins
- post-analysis: After analysis completes
- pre-quality-gate: Before quality gate validation
- post-quality-gate: After quality gate validation
- pre-sub-skill: Before each sub-skill execution
- post-sub-skill: After each sub-skill execution
- on-error: When errors occur
- on-degradation: When degradation level changes
- knowledge-update: When knowledge base is updated

Usage:
    from scripts.hooks import HookManager, HookContext

    hook_manager = HookManager()

    @hook_manager.register("pre-analysis")
    def my_pre_analysis_hook(context: HookContext) -> None:
        print(f"Starting analysis for: {context.requirements.get('object')}")

    hook_manager.emit("pre-analysis", context)
"""

from __future__ import annotations

import logging
import sys
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, TypeVar
from functools import wraps

# Configure logging
logger = logging.getLogger(__name__)


class HookType(Enum):
    """Enumeration of all hook types in the system."""

    PRE_ANALYSIS = "pre-analysis"
    POST_ANALYSIS = "post-analysis"
    PRE_QUALITY_GATE = "pre-quality-gate"
    POST_QUALITY_GATE = "post-quality-gate"
    PRE_SUB_SKILL = "pre-sub-skill"
    POST_SUB_SKILL = "post-sub-skill"
    ON_ERROR = "on-error"
    ON_DEGRADATION = "on-degradation"
    KNOWLEDGE_UPDATE = "knowledge-update"
    PRE_OUTPUT = "pre-output"
    POST_OUTPUT = "post-output"


class DegradationLevel(Enum):
    """Degradation level enumeration."""

    FULL_DATA = 0  # All primary sources available
    SOME_FAILURE = 1  # Some primary sources fail
    MOST_FAILURE = 2  # Most sources fail, knowledge base only
    CRITICAL_MISSING = 3  # Critical input missing
    ALL_FAILURE = 4  # All sources and knowledge base fail


@dataclass
class HookContext:
    """Context object passed to all hooks."""

    # Execution metadata
    execution_id: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    hook_type: Optional[HookType] = None

    # Input/Output data
    user_query: Optional[Dict[str, Any]] = None
    requirements: Optional[Dict[str, Any]] = None
    evidence_bundle: Optional[Dict[str, Any]] = None
    composition_spec: Optional[Dict[str, Any]] = None
    final_report: Optional[Dict[str, Any]] = None

    # State tracking
    current_step: int = 0
    total_steps: int = 6
    degradation_level: DegradationLevel = DegradationLevel.FULL_DATA

    # Quality gate tracking
    quality_gates_passed: List[str] = field(default_factory=list)
    quality_gates_failed: List[str] = field(default_factory=list)
    quality_gates_retried: Dict[str, int] = field(default_factory=dict)

    # Error tracking
    errors: List[Dict[str, Any]] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)

    # Sub-skill tracking
    sub_skill_results: Dict[str, Any] = field(default_factory=dict)

    # Custom data
    custom_data: Dict[str, Any] = field(default_factory=dict)

    def add_error(self, error_type: str, message: str, details: Optional[Dict] = None) -> None:
        """Add an error to the context."""
        self.errors.append({
            "type": error_type,
            "message": message,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "details": details or {}
        })
        logger.error(f"HookContext error: {error_type} - {message}")

    def add_warning(self, message: str) -> None:
        """Add a warning to the context."""
        self.warnings.append(message)
        logger.warning(f"HookContext warning: {message}")

    def set_degradation(self, level: DegradationLevel, reason: str) -> None:
        """Set degradation level with reason."""
        old_level = self.degradation_level
        self.degradation_level = level
        self.custom_data["degradation_reason"] = reason

        if level != old_level:
            logger.info(f"Degradation level changed: {old_level.name} -> {level.name} ({reason})")


@dataclass
class HookResult:
    """Result returned by hook functions."""

    success: bool = True
    data: Dict[str, Any] = field(default_factory=dict)
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    should_continue: bool = True

    def add_error(self, message: str) -> None:
        """Add an error to the result."""
        self.errors.append(message)
        self.success = False

    def add_warning(self, message: str) -> None:
        """Add a warning to the result."""
        self.warnings.append(message)


HookFunction = Callable[[HookContext], HookResult]
T = TypeVar("T")


class HookManager:
    """
    Manages registration, execution, and coordination of hooks throughout
    the meditation music composition lifecycle.
    """

    def __init__(self):
        """Initialize the hook manager with empty hook registries."""
        self._hooks: Dict[HookType, List[HookFunction]] = {
            hook_type: [] for hook_type in HookType
        }
        self._hook_metadata: Dict[HookType, List[Dict[str, Any]]] = {
            hook_type: [] for hook_type in HookType
        }
        self._enabled = True
        self._execution_log: List[Dict[str, Any]] = []

    def register(
        self,
        hook_type: HookType,
        priority: int = 100,
        name: Optional[str] = None,
        condition: Optional[Callable[[HookContext], bool]] = None
    ) -> Callable[[HookFunction], HookFunction]:
        """
        Decorator to register a hook function.

        Args:
            hook_type: The type of hook to register for
            priority: Execution priority (lower = earlier execution, default 100)
            name: Optional name for the hook (defaults to function name)
            condition: Optional callable to determine if hook should run

        Returns:
            Decorator function

        Example:
            @hook_manager.register(HookType.PRE_ANALYSIS, priority=10)
            def my_hook(context: HookContext) -> HookResult:
                return HookResult(success=True)
        """
        def decorator(func: HookFunction) -> HookFunction:
            @wraps(func)
            def wrapper(context: HookContext) -> HookResult:
                if not self._enabled:
                    return HookResult(success=True)

                if condition is not None and not condition(context):
                    return HookResult(success=True)

                try:
                    return func(context)
                except Exception as e:
                    logger.exception(f"Hook {name or func.__name__} failed: {e}")
                    result = HookResult(success=False)
                    result.add_error(f"Hook execution failed: {str(e)}")
                    return result

            # Register the wrapped function
            self._hooks[hook_type].append(wrapper)
            self._hook_metadata[hook_type].append({
                "function": func.__name__,
                "name": name or func.__name__,
                "priority": priority,
                "condition": condition is not None,
                "registered_at": datetime.now(timezone.utc).isoformat()
            })

            # Sort by priority
            self._hooks[hook_type].sort(
                key=lambda h: self._get_priority(hook_type, h)
            )

            logger.debug(f"Registered hook: {name or func.__name__} for {hook_type.value}")
            return wrapper

        return decorator

    def _get_priority(self, hook_type: HookType, func: HookFunction) -> int:
        """Get the priority of a registered hook function."""
        for i, registered_func in enumerate(self._hooks[hook_type]):
            if registered_func == func:
                return self._hook_metadata[hook_type][i]["priority"]
        return 100

    def emit(
        self,
        hook_type: HookType,
        context: HookContext,
        stop_on_error: bool = False
    ) -> List[HookResult]:
        """
        Emit a hook event, executing all registered hooks for that type.

        Args:
            hook_type: The type of hook to emit
            context: The hook context to pass to all hooks
            stop_on_error: If True, stop execution on first error

        Returns:
            List of HookResult objects from all executed hooks
        """
        if not self._enabled:
            return []

        results = []
        context.hook_type = hook_type

        logger.debug(f"Emitting hook: {hook_type.value}")

        for hook_func in self._hooks[hook_type]:
            try:
                result = hook_func(context)
                results.append(result)

                # Log execution
                self._execution_log.append({
                    "hook_type": hook_type.value,
                    "function": hook_func.__name__,
                    "success": result.success,
                    "timestamp": datetime.now(timezone.utc).isoformat()
                })

                if not result.success and stop_on_error:
                    logger.error(f"Hook {hook_func.__name__} failed, stopping execution")
                    break

                if not result.should_continue:
                    logger.info(f"Hook {hook_func.__name__} requested stop")
                    break

            except Exception as e:
                logger.exception(f"Hook {hook_func.__name__} raised exception: {e}")
                result = HookResult(success=False)
                result.add_error(f"Hook raised exception: {str(e)}")
                results.append(result)

                if stop_on_error:
                    break

        return results

    def enable(self) -> None:
        """Enable hook execution."""
        self._enabled = True
        logger.info("Hook system enabled")

    def disable(self) -> None:
        """Disable hook execution."""
        self._enabled = False
        logger.info("Hook system disabled")

    def clear(self, hook_type: Optional[HookType] = None) -> None:
        """
        Clear registered hooks.

        Args:
            hook_type: If specified, only clear hooks of this type;
                      otherwise clear all hooks
        """
        if hook_type is not None:
            self._hooks[hook_type].clear()
            self._hook_metadata[hook_type].clear()
            logger.info(f"Cleared hooks for type: {hook_type.value}")
        else:
            for hook_t in HookType:
                self._hooks[hook_t].clear()
                self._hook_metadata[hook_t].clear()
            logger.info("Cleared all hooks")

    def get_hooks_info(self, hook_type: Optional[HookType] = None) -> Dict[str, Any]:
        """
        Get information about registered hooks.

        Args:
            hook_type: If specified, only return info for this type;
                      otherwise return all hook info

        Returns:
            Dictionary with hook registration information
        """
        if hook_type is not None:
            return {
                "hook_type": hook_type.value,
                "count": len(self._hooks[hook_type]),
                "hooks": self._hook_metadata[hook_type]
            }

        return {
            "total_hooks": sum(len(hooks) for hooks in self._hooks.values()),
            "hooks_by_type": {
                hook_type.value: {
                    "count": len(self._hooks[hook_type]),
                    "hooks": self._hook_metadata[hook_type]
                }
                for hook_type in HookType
            }
        }

    def get_execution_log(self, limit: int = 100) -> List[Dict[str, Any]]:
        """
        Get the execution log.

        Args:
            limit: Maximum number of log entries to return

        Returns:
            List of execution log entries
        """
        return self._execution_log[-limit:]


# Global hook manager instance
_global_hook_manager: Optional[HookManager] = None


def get_hook_manager() -> HookManager:
    """
    Get the global hook manager instance.

    Returns:
        The global HookManager instance
    """
    global _global_hook_manager
    if _global_hook_manager is None:
        _global_hook_manager = HookManager()
    return _global_hook_manager


def reset_hook_manager() -> None:
    """Reset the global hook manager (useful for testing)."""
    global _global_hook_manager
    _global_hook_manager = None


# Convenience decorator for registering hooks
def hook(
    hook_type: HookType,
    priority: int = 100,
    name: Optional[str] = None
) -> Callable[[HookFunction], HookFunction]:
    """
    Convenience decorator for registering hooks.

    Usage:
        @hook(HookType.PRE_ANALYSIS, priority=10)
        def my_hook(context: HookContext) -> HookResult:
            return HookResult(success=True)
    """
    return get_hook_manager().register(hook_type, priority=priority, name=name)


# Built-in hooks
def register_builtin_hooks(manager: HookManager) -> None:
    """
    Register built-in hooks that provide core functionality.

    Args:
        manager: The HookManager to register hooks with
    """

    @manager.register(HookType.ON_ERROR, priority=1)
    def log_error(context: HookContext) -> HookResult:
        """Log errors to the context and logging system."""
        if context.errors:
            for error in context.errors:
                logger.error(f"Error in execution: {error['type']} - {error['message']}")
        return HookResult(success=True)

    @manager.register(HookType.ON_DEGRADATION, priority=1)
    def log_degradation(context: HookContext) -> HookResult:
        """Log degradation level changes."""
        if context.degradation_level != DegradationLevel.FULL_DATA:
            logger.warning(
                f"Degradation level: {context.degradation_level.name} - "
                f"{context.custom_data.get('degradation_reason', 'Unknown')}"
            )
        return HookResult(success=True)

    @manager.register(HookType.POST_QUALITY_GATE, priority=50)
    def update_quality_gate_tracking(context: HookContext) -> HookResult:
        """Update quality gate pass/fail tracking."""
        if context.quality_gates_failed:
            logger.warning(f"Quality gates failed: {context.quality_gates_failed}")
        return HookResult(success=True)

    @manager.register(HookType.PRE_OUTPUT, priority=100)
    def validate_output_ready(context: HookContext) -> HookResult:
        """Validate that output is ready for delivery."""
        result = HookResult()
        if context.final_report is None:
            result.add_error("Final report not available")
            result.should_continue = False
        return result

    logger.info("Registered built-in hooks")


if __name__ == "__main__":
    # Example usage
    logging.basicConfig(level=logging.DEBUG)

    # Create hook manager
    manager = HookManager()

    # Register built-in hooks
    register_builtin_hooks(manager)

    # Register custom hook
    @manager.register(HookType.PRE_ANALYSIS, priority=10, name="custom-pre-analysis")
    def custom_pre_analysis(context: HookContext) -> HookResult:
        print(f"Custom pre-analysis hook: {context.execution_id}")
        return HookResult(success=True, data={"custom_value": 123})

    # Create context and emit hook
    context = HookContext(execution_id="test-001")
    context.user_query = {"query": "test query"}

    results = manager.emit(HookType.PRE_ANALYSIS, context)

    print(f"\nHook execution results:")
    for i, result in enumerate(results):
        print(f"  Hook {i}: success={result.success}, data={result.data}")

    print(f"\nHooks info: {manager.get_hooks_info()}")
