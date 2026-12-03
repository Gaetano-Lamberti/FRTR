% Example 5.5 - PFR and CSTR in series, second order, Da = 1 each
Da = 1.0;                         % kA CA0 tau, c = CA/CA0
pfr  = @(c) c./(1 + Da*c);                    % 1/c_out = 1/c_in + Da
cstr = @(c) (-1 + sqrt(1 + 4*Da*c))/(2*Da);   % c_in - c = Da c^2
fprintf('PFR first:  X = %.3f\n', 1 - cstr(pfr(1)))
fprintf('CSTR first: X = %.3f\n', 1 - pfr(cstr(1)))
