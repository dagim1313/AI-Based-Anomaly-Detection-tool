
from keras.models import Model
from keras.layers import Input, Dense
from keras import regularizers
import numpy as np





def autoencoder(X, contamination=0.05, epochs=50, batch_size=32):
    """
    Detect anomalies using an autoencoder on preprocessed (cleaned & scaled) data.

    Parameters:
    - X: np.array or pandas DataFrame (already scaled)
    - contamination: float, estimated outlier proportion
    - epochs: int, number of training epochs
    - batch_size: int, batch size for training

    Returns:
    - labels: np.array of -1 (anomaly) or 1 (normal)
    - reconstruction_errors: np.array of reconstruction errors
    - model: trained autoencoder model
    """


    X_array = np.array(X)
    input_dim = X_array.shape[1]

    # Autoencoder architecture
    input_layer = Input(shape=(input_dim,))
    encoded = Dense(16, activation="relu", activity_regularizer=regularizers.l1(1e-5))(input_layer)
    encoded = Dense(8, activation="relu")(encoded)
    decoded = Dense(16, activation="relu")(encoded)
    output_layer = Dense(input_dim, activation='sigmoid')(decoded)

    autoencoder = Model(inputs=input_layer, outputs=output_layer)
    autoencoder.compile(optimizer='adam', loss='mse')

    # Train the autoencoder
    autoencoder.fit(X_array, X_array,
                    epochs=epochs,
                    batch_size=batch_size,
                    shuffle=True,
                    verbose=0)

    # Predict and compute reconstruction error
    X_pred = autoencoder.predict(X_array)
    mse = np.mean(np.power(X_array - X_pred, 2), axis=1)

    # Use percentile-based threshold
    threshold = np.percentile(mse, 100 * (1 - contamination))
    labels = np.where(mse > threshold, -1, 1)

    return labels, mse, autoencoder
