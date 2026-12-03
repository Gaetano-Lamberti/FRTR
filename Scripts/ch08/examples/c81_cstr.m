% Case study 8.1 - single CSTR at the design conversion
hi_data
tau = CA0*X/r(X);                             % design equation of the CSTR
fprintf('-rA out = %.3f mol/(m3 h) = %.1f%% of the inlet\n', r(X), 100*r(X)/r(0))
fprintf('tau = %.1f h, V = %.0f m3\n', tau, v0*tau)
