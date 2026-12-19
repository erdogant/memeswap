
Save and Load
''''''''''''''

Saving and loading models is desired as the learning proces of a model for ``memeswap`` can take up to hours.
In order to accomplish this, we created two functions: function :func:`memeswap.save` and function :func:`memeswap.load`
Below we illustrate how to save and load models.


Saving
----------------

Saving a learned model can be done using the function :func:`memeswap.save`:

.. code:: python

    import memeswap

    # Load example data
    X,y_true = memeswap.load_example()

    # Learn model
    model = memeswap.fit_transform(X, y_true, pos_label='bad')

    Save model
    status = memeswap.save(model, 'learned_model_v1')



Loading
----------------------

Loading a learned model can be done using the function :func:`memeswap.load`:

.. code:: python

    import memeswap

    # Load model
    model = memeswap.load(model, 'learned_model_v1')

