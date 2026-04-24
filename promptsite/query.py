from typing import TYPE_CHECKING, Any, Dict, List

import pandas as pd

if TYPE_CHECKING:
    from .core import PromptSite


class Query:
    """Query module for PromptSite.

    This module provides query functionality for retrieving and filtering prompts, versions,
    and runs from a PromptSite instance. It includes base Query class and specialized query
    classes for different types of data.

    Classes:
        Query: Base query class providing common query functionality
        PromptQuery: Query class for retrieving and filtering prompts
        VersionQuery: Query class for retrieving and filtering versions
        RunQuery: Query class for retrieving and filtering runs

    Example:
        ps = PromptSite()
        # Get all prompts as list of dicts
        prompts = ps.prompts.all()
        # Get all prompts as DataFrame
        prompts_df = ps.prompts.as_df()
        # Get specific columns from versions
        versions_df = ps.versions.only(['version_id', 'content']).as_df()
        # Filter runs by prompt_id
        runs_df = ps.runs.where(prompt_id='prompt1').as_df()
    """

    def __init__(self, ps: "PromptSite"):
        """Initialize the query.

        Args:
            ps: PromptSite instance
        """
        self.ps = ps
        self.columns = None

    def one(self) -> Dict[str, Any]:
        """Get the first item in the query."""
        pass

    def all(self) -> List[Dict[str, Any]]:
        """Get all prompts."""
        raise NotImplementedError("This method must be implemented by the subclass.")

    def only(self, columns: List[str]) -> "Query":
        """Select only the specified columns."""
        pass

    def where(self, **kwargs) -> "Query":
        """Filter the query."""
        raise NotImplementedError("This method must be implemented by the subclass.")

    def as_df(self) -> pd.DataFrame:
        """Get the results as a pandas DataFrame."""
        pass


class PromptQuery(Query):
    """Query Class for prompts.

    This class provides a query interface for retrieving and filtering prompts from a PromptSite instance.
    It allows for selecting specific columns, filtering by attributes, and retrieving the prompts.
    """

    def __init__(self, ps: "PromptSite"):
        """Initialize the query."""
        super().__init__(ps)
        self.prompt_id = None

    def all(self) -> List[Dict[str, Any]]:
        """Get all prompts.

        Returns:
            List[Dict[str, Any]]: A list of dictionaries containing prompt data
        """
        pass

    def where(self, prompt_id: str) -> "PromptQuery":
        """Filter the query.

        Args:
            prompt_id: The ID of the prompt to filter by

        Returns:
            PromptQuery: The filtered query
        """
        pass


class VersionQuery(Query):
    """Query Class for versions.

    This class provides a query interface for retrieving and filtering versions from a PromptSite instance.
    It allows for selecting specific columns, filtering by attributes, and retrieving the versions.
    """

    def __init__(self, ps: "PromptSite"):
        """Initialize the query.

        Args:
            ps: PromptSite instance
        """
        super().__init__(ps)
        self.prompt_id = None
        self.version_id = None

    def all(self) -> List[Dict[str, Any]]:
        """Get all versions.

        Returns:
            List[Dict[str, Any]]: A list of dictionaries for versions
        """
        pass

    def where(self, prompt_id: str, version_id: str = None) -> "VersionQuery":
        """Filter the query.

        Args:
            prompt_id: The ID of the prompt to filter by
            version_id: The ID of the version to filter by

        Returns:
            VersionQuery: The filtered query
        """
        pass


class RunQuery(Query):
    """Query Class for runs.

    This class provides a query interface for retrieving and filtering runs from a PromptSite instance.
    It allows for selecting specific columns, filtering by attributes, and retrieving the runs.
    """

    def __init__(self, ps: "PromptSite"):
        """Initialize the query.

        Args:
            ps: PromptSite instance
        """
        super().__init__(ps)
        self.prompt_id = None
        self.version_id = None
        self.run_id = None

    def all(self) -> List[Dict[str, Any]]:
        """Get all runs.

        Returns:
            List[Dict[str, Any]]: A list of dictionaries for runs
        """
        pass

    def where(
        self, prompt_id: str, version_id: str = None, run_id: str = None
    ) -> "RunQuery":
        """Filter the query.

        Args:
            prompt_id: The ID of the prompt to filter by
            version_id: The ID of the version to filter by
            run_id: The ID of the run to filter by

        Returns:
            RunQuery: The filtered query
        """
        pass
