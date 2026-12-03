% Case study 8.1 - plug-flow reactor: area under the Levenspiel curve
hi_data
tau = CA0*integral(@(x) 1./r(x), 0, X);       % Eq. (5.5)
xs = [0:0.01:X, X];                           % spreadsheet grid, last step shorter
tau_tr = CA0*trapz(xs, 1./r(xs));             % trapezoidal rule
fprintf('tau = %.2f h (trapezoids, step 0.01: %.2f h), V = %.1f m3\n', tau, tau_tr, v0*tau)
