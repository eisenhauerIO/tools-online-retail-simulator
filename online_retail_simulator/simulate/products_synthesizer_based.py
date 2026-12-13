"""
Synthesizer-based product simulation.
Reads a DataFrame from the path specified in config['SYNTHESIZER']['dataframe_path'].
No error handling, hard failures only.
"""

from typing import Dict

import numpy as np
import pandas as pd


def simulate_products_synthesizer_based(config: Dict) -> pd.DataFrame:
    """
    Generate synthetic products using Gaussian Copula synthesizer.
    Args:
        config: Complete configuration dictionary
    Returns:
        DataFrame of synthetic products
    """
    try:
        from sdv.metadata import Metadata
        from sdv.single_table import GaussianCopulaSynthesizer
    except ImportError:
        raise ImportError(
            "SDV is required for synthesizer-based simulation. "
            "Install with: pip install online-retail-simulator[synthesizer]"
        )

    params = config["SYNTHESIZER"]["PRODUCTS"]["PARAMS"]
    training_data_path, num_rows, seed = (
        params["training_data_path"],
        params["num_rows"],
        params["seed"],
    )

    # Load training data
    training_data = pd.read_csv(training_data_path)

    # Step 1: Create metadata and synthesizer
    tables = {"products": training_data}
    metadata = Metadata.detect_from_dataframes(tables)
    synthesizer = GaussianCopulaSynthesizer(metadata)

    # Step 2: Train the synthesizer
    synthesizer.fit(tables)

    # Step 3: Generate synthetic data with seed (legacy API required by SDV internals)
    np.random.seed(seed)
    synthetic_data = synthesizer.sample(num_rows=num_rows)["products"]

    return synthetic_data
