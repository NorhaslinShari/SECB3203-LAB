import numpy as np
import pytest

from arrays import cpm, log2p, zscore_rows


def test_zscore_rows_normal():
    n = zscore_rows(np.array([[1.0, 2.0, 3.0]]))
    assert n[0] == pytest.approx([-1.2247449, 0.0, 1.2247449])

def test_zscore_rows_zero_variance():
    x = zscore_rows(np.array([[2.0, 2.0, 2.0]]))
    assert x[0].tolist() == [0.0, 0.0, 0.0]

def test_zscore_mean_and_std():
    x = zscore_rows(np.array([[1.0, 4.0, 3.0], [4.0, 6.0, 8.0]]))
    assert np.allclose(x.mean(axis=1), 0)
    assert np.allclose(x.std(axis=1), 1)

def test_cpm_with_3rows_and_2cols():
    x = np.array([[3, 8], [2, 4], [3, 6]])
    expected = np.array([[375_000, 444_444.44444444], [250_000, 222_222.22222222], [375_000, 333_333.33333333]])
    assert cpm(x)== pytest.approx(expected) 

def test_most_variable_gene_before_and_after():
    counts = np.genfromtxt(
            "data/counts_matrix.csv",
            delimiter=",",
            skip_header=1,
            usecols=range(1, 7)
        )

     # Before transformation
    before = np.var(counts, axis=1)
    x = np.argmax(before) + 1
    assert x == 9  


     # After transformation
    after = np.var(log2p(cpm(counts)), axis=1)
    y = np.argmax(after) + 1
    assert y == 3