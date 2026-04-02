"""
Bengali Fake News Detection - LSTM Ensemble Model

Multi-layered LSTM architecture with ensemble aggregation
for fake news classification.
"""

import tensorflow as tf
from tensorflow.keras import layers, Model


def build_lstm_model(
    vocab_size: int,
    embedding_dim: int = 128,
    lstm_units: list = [128, 64, 32],
    dropout_rate: float = 0.3
) -> Model:
    """Build a multi-layered LSTM model for text classification."""

    inputs = layers.Input(shape=(None,), dtype='int32')

    x = layers.Embedding(vocab_size, embedding_dim, mask_zero=True)(inputs)

    for i, units in enumerate(lstm_units):
        return_sequences = i < len(lstm_units) - 1
        x = layers.LSTM(units, return_sequences=return_sequences)(x)
        x = layers.Dropout(dropout_rate)(x)

    x = layers.Dense(64, activation='relu')(x)
    x = layers.Dropout(dropout_rate)(x)
    outputs = layers.Dense(1, activation='sigmoid')(x)

    model = Model(inputs=inputs, outputs=outputs)
    model.compile(
        optimizer='adam',
        loss='binary_crossentropy',
        metrics=['accuracy', 'precision', 'recall']
    )
    return model


def build_ensemble(
    n_models: int = 5,
    vocab_size: int = 50000,
    **kwargs
) -> list:
    """Build an ensemble of LSTM models with different initializations."""
    models = []
    for i in range(n_models):
        tf.random.set_seed(i * 42)
        model = build_lstm_model(vocab_size, **kwargs)
        models.append(model)
    return models


def ensemble_predict(models: list, X) -> float:
    """Aggregate predictions from ensemble using weighted voting."""
    predictions = []
    for model in models:
        pred = model.predict(X, verbose=0)
        predictions.append(pred)

    avg_prediction = sum(predictions) / len(predictions)
    return (avg_prediction > 0.5).astype(int)
