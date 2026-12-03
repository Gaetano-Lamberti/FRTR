% Example 4.4 - rates from fitted curves
t  = [0 .5 1 1.5 2 3 4 6 8 10]';
CA = [1 .806 .663 .571 .493 .381 .287 .173 .107 .065]';
% (a) polynomial of degree 4
P  = polyfit(t, CA, 4);
rP = -polyval(polyder(P), t);
% (b) CA = CA0 [a exp(-b t) + (1-a) exp(-c t)]
f  = @(q, t) q(1)*exp(-q(2)*t) + (1 - q(1))*exp(-q(3)*t);
q  = lsqcurvefit(f, [0.3 1 0.2], t, CA);   % Optimization Toolbox
rE = q(1)*q(2)*exp(-q(2)*t) + (1 - q(1))*q(3)*exp(-q(3)*t);
fprintf('a = %.3f, b = %.2f, c = %.3f\n', q)
fprintf('max dev: poly %.3f, exp %.3f\n', ...
        max(abs(polyval(P, t) - CA)), max(abs(f(q, t) - CA)))
fprintf('%8.3f %8.3f\n', [rP rE]')
