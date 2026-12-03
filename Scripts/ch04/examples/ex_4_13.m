% Example 4.13 - third order, const. V, and 2A + B at variable V
t  = [0 2 4 6 8 10 14 18 24 30]';
CA = [8.02 7.23 6.55 5.89 5.72 5.35 4.74 4.46 4.00 3.67]';
v  = [1 .890 .841 .814 .792 .782 .762 .754 .742 .734]';
n0 = 24.06;  nA0 = 16.04;  nB0 = 8.02;           % V0 = 1 m3
G1 = 0.5*(1./CA.^2 - 1/CA(1)^2);                 % Eq. (4.35)
f  = @(x) (1 - x/n0).^2./((nA0 - 2*x).^2.*(nB0 - x));
G2 = arrayfun(@(vi) integral(f, 0, n0*(1 - vi)), v);  % numerical
fprintf('integral: k = %.4g\n', ([G1 G2]'*t)/(t'*t))
r = -cdiff(t, CA);  C = CA(2:end-1);
P = polyfit(log(C), log(r), 1);                  % differential
fprintf('differential: n = %.1f, k(n=3) = %.3g\n', P(1), ...
        (C.^3'*r)/sum(C.^6))

function d = cdiff(t, y)          % centered differences, Eq. (4.8)
dm = t(2:end-1) - t(1:end-2);  dp = t(3:end) - t(2:end-1);
d = (dp.*(y(2:end-1) - y(1:end-2))./dm ...
     + dm.*(y(3:end) - y(2:end-1))./dp)./(dm + dp);
end
